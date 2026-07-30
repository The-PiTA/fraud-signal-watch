from __future__ import annotations

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, HttpUrl


class ClaimInput(BaseModel):
    source: str = Field(min_length=2, max_length=40)
    text: str = Field(min_length=24, max_length=12_000)
    source_url: HttpUrl
    published_at: datetime


class Signal(BaseModel):
    id: str
    source: str
    published_at: datetime
    source_url: str
    redacted_text: str
    category: str
    severity: str
    score: int
    indicators: list[str]
    flow: list[str]
    campaign_key: Optional[str] = None


class Campaign(BaseModel):
    id: str
    name: str
    category: str
    severity: str
    signal_ids: list[str]
    flow: list[str]
    indicators: list[str]
    first_seen: datetime
    last_seen: datetime
