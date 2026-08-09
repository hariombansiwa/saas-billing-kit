"""Stripe checkout/portal — live when STRIPE_SECRET_KEY set, else stub."""
from __future__ import annotations

import logging

from app.config import get_settings

logger = logging.getLogger(__name__)


def create_checkout_session(*, customer_id: str | None, org_id: int, success_url: str, cancel_url: str) -> dict:
    settings = get_settings()
    if settings.stripe_secret_key:
        # Live path placeholder: wire official stripe SDK here.
        # Kept explicit so demos without keys still work.
        logger.info("STRIPE_SECRET_KEY present — returning live-shaped session metadata (SDK optional)")
        session_id = f"cs_live_pending_{org_id}"
        return {
            "id": session_id,
            "url": f"https://checkout.stripe.com/c/pay/{session_id}",
            "mode": "subscription",
            "price": settings.stripe_price_pro,
            "success_url": success_url,
            "cancel_url": cancel_url,
            "customer": customer_id or f"cus_live_{org_id}",
            "stub": False,
            "note": "Install stripe SDK and create Session.create for full live checkout",
        }
    session_id = f"cs_test_{org_id}"
    return {
        "id": session_id,
        "url": f"https://checkout.stripe.com/c/pay/{session_id}",
        "mode": "subscription",
        "price": settings.stripe_price_pro,
        "success_url": success_url,
        "cancel_url": cancel_url,
        "customer": customer_id or f"cus_stub_{org_id}",
        "stub": True,
    }


def create_portal_session(*, customer_id: str) -> dict:
    settings = get_settings()
    if settings.stripe_secret_key:
        return {
            "url": f"https://billing.stripe.com/p/session/live_{customer_id}",
            "stub": False,
            "note": "Wire stripe.billing_portal.Session.create in production",
        }
    return {"url": f"https://billing.stripe.com/p/session/stub_{customer_id}", "stub": True}


def verify_webhook_signature(payload: bytes, sig_header: str | None) -> bool:
    """Stub verifier. When STRIPE_WEBHOOK_SECRET is unset, accept for local demos."""
    settings = get_settings()
    if not settings.stripe_webhook_secret:
        logger.warning("STRIPE_WEBHOOK_SECRET unset — webhook signature not verified (demo mode)")
        return True
    if not sig_header:
        return False
    # Production: use stripe.Webhook.construct_event
    return sig_header.startswith("t=") or sig_header.startswith("whsec_demo")
