"""Write the files a small host reads instead of holding the data in memory.

Run once, while the image is built: `python -m mplads.api.prepare`. Without these files the
service builds the same tables in memory at start-up, which needs about twice the room.
"""

from __future__ import annotations

from mplads import chat, config
from mplads.api.app import store
from mplads.api.stores import write_mapped


def main() -> None:
    data = store()  # also converts the case files to SQLite
    assert len(data.cases_by_ref), "no case files to serve"
    tables = {
        "corpus.arrow": data.corpus,
        "search.arrow": chat._haystack().to_frame("text"),
        "concerning.arrow": data.duplicate_pairs.concerning(),
    }
    for name, frame in tables.items():
        write_mapped(frame, config.ARTIFACTS / name)
        print(f"{name}: {len(frame):,} rows")


if __name__ == "__main__":
    main()
