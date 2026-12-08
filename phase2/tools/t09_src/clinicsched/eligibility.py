"""Insurance eligibility check. In production this calls the payer gateway; here it simulates its latency."""
from __future__ import annotations

import time

GATEWAY_LATENCY_SECONDS = 0.02


def verify(patient_id: int) -> bool:
    time.sleep(GATEWAY_LATENCY_SECONDS)
    return True
