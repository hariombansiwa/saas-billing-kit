"""Optional OpenAI-compatible client. Falls back when no key is set."""
from __future__ import annotations

import logging
from typing import Any

import httpx

logger = logging.getLogger(__name__)


def llm_enabled(settings: Any) -> bool:
    return bool(getattr(settings, "openai_api_key", "") or "")


async def chat_completion(
    *,
    settings: Any,
    system: str,
    user: str,
    temperature: float = 0.2,
    max_tokens: int = 800,
) -> str | None:
    if not llm_enabled(settings):
        return None
    base = (getattr(settings, "openai_base_url", None) or "https://api.openai.com/v1").rstrip("/")
    model = getattr(settings, "openai_model", "gpt-4o-mini")
    headers = {
        "Authorization": f"Bearer {settings.openai_api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": model,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    }
    try:
        async with httpx.AsyncClient(timeout=45.0) as client:
            resp = await client.post(f"{base}/chat/completions", headers=headers, json=payload)
            resp.raise_for_status()
            data = resp.json()
            return data["choices"][0]["message"]["content"]
    except Exception as exc:  # noqa: BLE001
        logger.warning("LLM call failed, using fallback: %s", exc)
        return None


def chat_completion_sync(*, settings: Any, system: str, user: str, temperature: float = 0.2, max_tokens: int = 800) -> str | None:
    if not llm_enabled(settings):
        return None
    base = (getattr(settings, "openai_base_url", None) or "https://api.openai.com/v1").rstrip("/")
    model = getattr(settings, "openai_model", "gpt-4o-mini")
    headers = {
        "Authorization": f"Bearer {settings.openai_api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": model,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    }
    try:
        with httpx.Client(timeout=45.0) as client:
            resp = client.post(f"{base}/chat/completions", headers=headers, json=payload)
            resp.raise_for_status()
            data = resp.json()
            return data["choices"][0]["message"]["content"]
    except Exception as exc:  # noqa: BLE001
        logger.warning("LLM call failed, using fallback: %s", exc)
        return None
