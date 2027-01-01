"""What a small host needs at start-up: every import declared, one load, a quick health check."""

from __future__ import annotations

import threading
import time
from pathlib import Path

from mplads.api import app as api


def test_the_pdf_library_is_in_the_serving_requirements():
    requirements = Path(__file__).parents[1] / "requirements-serve.txt"
    assert "fpdf2" in requirements.read_text(encoding="utf-8")


def test_simultaneous_first_requests_load_the_data_once(monkeypatch):
    loads = []

    def slow_store(_):
        loads.append(1)
        time.sleep(0.3)
        return type("Loaded", (), {"worklist": [1, 2]})()

    monkeypatch.setattr(api, "Store", slow_store)
    api._store.cache_clear()
    try:
        visitors = [threading.Thread(target=api.store) for _ in range(5)]
        for visitor in visitors:
            visitor.start()
        assert api.health()["leads"] is None  # answers while the load is still running
        for visitor in visitors:
            visitor.join()
        assert len(loads) == 1
        assert api.health()["leads"] == 2
    finally:
        api._store.cache_clear()
