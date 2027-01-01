"""What a small host needs at start-up: every import declared, one load, a quick health check."""

from __future__ import annotations

import io
import os
import threading
import time
from pathlib import Path

import pandas as pd
import pytest
from fastapi import HTTPException
from PIL import Image

from mplads import config, ocr
from mplads.api import app as api
from mplads.api import guard, stores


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


def test_a_mapped_table_reads_back_the_same_and_expires_with_its_source(tmp_path):
    frame = pd.DataFrame({"ref": ["a", None], "state": pd.Categorical(["Bihar", "Kerala"]),
                          "amount": [1.5, None], "open": [True, False]})
    source, mapped = tmp_path / "source.parquet", tmp_path / "table.arrow"
    source.touch()
    assert stores.read_mapped(mapped, source) is None  # not prepared
    stores.write_mapped(frame, mapped)
    os.utime(source, (1, 1))
    pd.testing.assert_frame_equal(stores.read_mapped(mapped, source), frame, check_dtype=False)
    os.utime(source, (4_000_000_000, 4_000_000_000))
    assert stores.read_mapped(mapped, source) is None  # the source changed since


def test_a_switched_off_reader_stays_off_when_asked_for_by_name(monkeypatch, tmp_path):
    monkeypatch.setattr(config, "OCR_IMAGE_ENGINES", ("none",))
    monkeypatch.setattr(ocr.ENGINES["rapidocr"], "available", lambda: True)
    assert ocr.read(tmp_path / "board.png", prefer="rapidocr")["available"] is False


def test_a_picture_that_opens_too_large_is_refused():
    def png(side):
        out = io.BytesIO()
        Image.new("1", (side, side)).save(out, "PNG")
        return out.getvalue()

    guard._refuse_huge_picture(png(4_000))
    guard._refuse_huge_picture(b"%PDF-1.7 not a picture")
    with pytest.raises(HTTPException) as refused:
        guard._refuse_huge_picture(png(6_000))
    assert refused.value.status_code == 413
