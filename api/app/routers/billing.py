from fastapi import APIRouter, Depends, Header, HTTPException, Request
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_db
from app.models import Membership, Organization, User
from app.schemas import CheckoutIn
from app.security import current_user, require_role
from app.services.stripe_stub import create_checkout_session, create_portal_session, verify_webhook_signature

router = APIRouter(prefix="/api/v1/billing", tags=["billing"])


@router.post("/checkout")
async def checkout(body: CheckoutIn, user: User = Depends(current_user), db: AsyncSession = Depends(get_db)) -> dict:
    m = await db.scalar(
        select(Membership).where(Membership.org_id == body.org_id, Membership.user_id == user.id)
    )
    if not m:
        raise HTTPException(404, "Org not found")
    require_role(m, {"owner", "admin"})
    org = await db.get(Organization, body.org_id)
    assert org
    session = create_checkout_session(
        customer_id=org.stripe_customer_id,
        org_id=org.id,
        success_url=body.success_url,
        cancel_url=body.cancel_url,
    )
    if not org.stripe_customer_id:
        org.stripe_customer_id = session["customer"]
        await db.commit()
    return session


@router.post("/portal/{org_id}")
async def portal(org_id: int, user: User = Depends(current_user), db: AsyncSession = Depends(get_db)) -> dict:
    m = await db.scalar(select(Membership).where(Membership.org_id == org_id, Membership.user_id == user.id))
    if not m:
        raise HTTPException(404, "Org not found")
    require_role(m, {"owner"})
    org = await db.get(Organization, org_id)
    assert org and org.stripe_customer_id
    return create_portal_session(customer_id=org.stripe_customer_id)


@router.post("/webhook")
async def stripe_webhook(
    request: Request,
    stripe_signature: str | None = Header(default=None, alias="Stripe-Signature"),
) -> dict:
    import json as _json

    raw = await request.body()
    if not verify_webhook_signature(raw, stripe_signature):
        raise HTTPException(400, "Invalid webhook signature")
    try:
        payload = _json.loads(raw.decode("utf-8") or "{}")
    except Exception:
        payload = {}
    event_type = payload.get("type", "unknown") if isinstance(payload, dict) else "unknown"
    return {"received": True, "type": event_type, "verified": True}
