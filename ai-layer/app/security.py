import hmac
import os

from fastapi import Header, HTTPException


def require_service_key(x_service_key: str = Header(default="")):
    """Only our Express API may call this service."""
    expected = os.getenv("AI_SERVICE_KEY", "")
    if not expected or not hmac.compare_digest(x_service_key.encode(), expected.encode()):
        raise HTTPException(status_code=401, detail="Invalid service key")
