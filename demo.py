"""Compare search over a current corpus and a pinned LanceDB snapshot."""
from pathlib import Path
from tempfile import TemporaryDirectory

import lancedb

QUERY = [1.0, 0.0]
INITIAL = [
    {"id": "eligibility", "text": "Income cap: $60,000", "vector": [1.0, 0.0]},
    {"id": "deadline", "text": "Apply by June 1", "vector": [0.0, 1.0]},
]
REVISION = {"id": "eligibility", "text": "Income cap: $75,000", "vector": [1.0, 0.0]}


def retrieve(table):
    result = table.search(QUERY).limit(1).to_list()[0]
    return result["id"], result["text"]


def run(path: Path):
    db = lancedb.connect(str(path))
    live = db.create_table("guidance", INITIAL)
    baseline_version = live.version
    live.merge_insert("id").when_matched_update_all().when_not_matched_insert_all().execute(
        [REVISION]
    )
    baseline = db.open_table("guidance")
    baseline.checkout(baseline_version)
    return (baseline_version, retrieve(baseline)), (live.version, retrieve(live))


if __name__ == "__main__":
    with TemporaryDirectory() as path:
        baseline, current = run(Path(path))
        for label, (version, (source, text)) in [("pinned", baseline), ("current", current)]:
            print(f"{label} v{version} [{source}] {text}")
