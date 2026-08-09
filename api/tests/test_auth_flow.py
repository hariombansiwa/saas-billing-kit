import pytest
from httpx import ASGITransport, AsyncClient


@pytest.fixture
async def client(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_URL", f"sqlite+aiosqlite:///{tmp_path}/test.db")
    monkeypatch.setenv("JWT_SECRET", "test-jwt")
    from app.config import get_settings
    from app import db as dbmod
    from app.main import app

    get_settings.cache_clear()
    dbmod.settings = get_settings()
    dbmod.engine = dbmod.create_async_engine(dbmod.settings.database_url, echo=False)
    dbmod.SessionLocal = dbmod.async_sessionmaker(dbmod.engine, expire_on_commit=False, class_=dbmod.AsyncSession)
    await dbmod.init_db()
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac
    get_settings.cache_clear()


@pytest.mark.asyncio
async def test_signup_login_me(client):
    r = await client.post(
        "/api/v1/auth/signup",
        json={"email": "owner@acme.example", "password": "Secret123!", "name": "Owner", "org_name": "Acme"},
    )
    assert r.status_code == 201
    token = r.json()["access_token"]
    login = await client.post(
        "/api/v1/auth/login",
        json={"email": "owner@acme.example", "password": "Secret123!"},
    )
    assert login.status_code == 200
    me = await client.get("/api/v1/auth/me/orgs", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200
    assert me.json()[0]["name"] == "Acme"
