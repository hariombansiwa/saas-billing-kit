"""Stripe checkout/portal stubs — replace with real stripe SDK in production."""
from app.config import get_settings


def create_checkout_session(*, customer_id: str | None, org_id: int, success_url: str, cancel_url: str) -> dict:
    settings = get_settings()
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
    return {"url": f"https://billing.stripe.com/p/session/stub_{customer_id}", "stub": True}
