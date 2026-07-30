"""Adapter cho dữ liệu đã được thu thập hợp pháp qua API, RSS, export hoặc webhook."""
from __future__ import annotations

from collections.abc import Iterable
from app.models import ClaimInput


def normalize_records(records: Iterable[dict]) -> list[ClaimInput]:
    return [ClaimInput.model_validate(record) for record in records]
