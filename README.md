# Replaying retrieval against a LanceDB snapshot

A RAG evaluation is hard to reproduce if the source corpus changes between runs. This example records a LanceDB table version, updates one synthetic eligibility document, then runs the same nearest-neighbor query against the pinned version and the current table. The document ID stays the same while the cited text changes.

## Run locally

Use Python 3.13 in a virtual environment.

```sh
python -m pip install -r requirements.txt
python demo.py
python -m unittest -v
```

Expected output:

```text
pinned v1 [eligibility] Income cap: $60,000
current v2 [eligibility] Income cap: $75,000
```

The smoke test verifies that the pinned version returns the original source and the current version returns the revision. The fixture uses handcrafted vectors and invented policy text, with no API keys or model downloads. The temporary database is cleaned up after each run. In a persistent evaluation pipeline, store the table version and retain its underlying snapshot for as long as you need to replay the run.
