import os

from dotenv import load_dotenv
from fastapi import Header, HTTPException, status

load_dotenv()


def verify_api_key(x_api_key: str | None = Header(default=None)):
    expected_key = os.getenv("API_KEY")

    if not x_api_key or x_api_key != expected_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key",
        )

    return x_api_key