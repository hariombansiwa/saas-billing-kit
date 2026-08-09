from pydantic import BaseModel, EmailStr, Field


class SignupIn(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)
    name: str
    org_name: str


class LoginIn(BaseModel):
    email: EmailStr
    password: str


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"


class OrgOut(BaseModel):
    id: int
    name: str
    slug: str
    plan: str
    role: str


class CheckoutIn(BaseModel):
    org_id: int
    success_url: str = "http://localhost:3000/billing?ok=1"
    cancel_url: str = "http://localhost:3000/billing?ok=0"
