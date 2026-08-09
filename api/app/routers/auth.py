import re
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.db import get_db
from app.models import Membership, Organization, User
from app.schemas import LoginIn, OrgOut, SignupIn, TokenOut
from app.security import create_token, current_user, hash_password, verify_password

router = APIRouter(prefix="/api/v1/auth", tags=["auth"])


def slugify(name: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return s or "org"


@router.post("/signup", response_model=TokenOut, status_code=201)
async def signup(body: SignupIn, db: AsyncSession = Depends(get_db)) -> TokenOut:
    existing = await db.scalar(select(User).where(User.email == str(body.email).lower()))
    if existing:
        raise HTTPException(400, "Email already registered")
    user = User(email=str(body.email).lower(), password_hash=hash_password(body.password), name=body.name)
    db.add(user)
    await db.flush()
    org = Organization(name=body.org_name, slug=slugify(body.org_name))
    db.add(org)
    await db.flush()
    db.add(Membership(org_id=org.id, user_id=user.id, role="owner"))
    await db.commit()
    return TokenOut(access_token=create_token(user.id))


@router.post("/login", response_model=TokenOut)
async def login(body: LoginIn, db: AsyncSession = Depends(get_db)) -> TokenOut:
    user = await db.scalar(select(User).where(User.email == str(body.email).lower()))
    if not user or not verify_password(body.password, user.password_hash):
        raise HTTPException(401, "Invalid credentials")
    return TokenOut(access_token=create_token(user.id))


@router.get("/me/orgs", response_model=list[OrgOut])
async def my_orgs(user: User = Depends(current_user), db: AsyncSession = Depends(get_db)) -> list[OrgOut]:
    result = await db.execute(select(Membership).where(Membership.user_id == user.id))
    memberships = list(result.scalars().all())
    out: list[OrgOut] = []
    for m in memberships:
        org = await db.get(Organization, m.org_id)
        if org:
            out.append(OrgOut(id=org.id, name=org.name, slug=org.slug, plan=org.plan, role=m.role))
    return out
