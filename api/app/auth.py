from fastapi import Header, HTTPException

from app.config import get_settings


def require_admin(
    x_admin_key: str | None = Header(default=None, alias="X-Admin-Key"),
    x_admin_token: str | None = Header(default=None, alias="X-Admin-Token"),
) -> None:
    """Require X-Admin-Key (preferred) or legacy X-Admin-Token."""
    settings = get_settings()
    expected = {
        getattr(settings, "admin_api_key", None) or "",
        getattr(settings, "admin_token", None) or "",
    }
    expected.discard("")
    provided = x_admin_key or x_admin_token
    if not expected or provided not in expected:
        raise HTTPException(status_code=401, detail="Invalid admin key")
