from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

from app.models import Campaign, ClaimInput, Signal
from app.services.analyzer import analyze

ROOT = Path(__file__).resolve().parents[3]
SAMPLE_FILE = ROOT / "data" / "sample" / "claims.ndjson"


class SignalStore:
    def __init__(self) -> None:
        self.signals: dict[str, Signal] = {}
        self.load_samples()

    def load_samples(self) -> None:
        for line in SAMPLE_FILE.read_text(encoding="utf-8").splitlines():
            if line.strip():
                self.add(ClaimInput.model_validate_json(line))

    def add(self, claim: ClaimInput) -> Signal:
        signal = analyze(claim)
        self.signals[signal.id] = signal
        return signal

    def feed(self) -> list[Signal]:
        return sorted(self.signals.values(), key=lambda item: item.published_at, reverse=True)

    def campaigns(self) -> list[Campaign]:
        groups: dict[str, list[Signal]] = defaultdict(list)
        for signal in self.signals.values():
            if signal.campaign_key:
                groups[signal.campaign_key].append(signal)
        output = []
        for key, items in groups.items():
            ordered = sorted(items, key=lambda item: item.published_at)
            latest = ordered[-1]
            output.append(Campaign(id=f"camp-{key}", name=f"Cụm dấu hiệu: {latest.category}", category=latest.category, severity=max(items, key=lambda item: item.score).severity, signal_ids=[item.id for item in ordered], flow=latest.flow, indicators=sorted({indicator for item in items for indicator in item.indicators}), first_seen=ordered[0].published_at, last_seen=latest.published_at))
        return sorted(output, key=lambda item: item.last_seen, reverse=True)


store = SignalStore()
