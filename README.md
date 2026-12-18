## Inventory starter (Week 1)
Run: `python3 inventory.py fixtures`
Fixtures: 3 synthetic .sas files (claims, exposure, summary).
Expected: "Found 3 SAS files." and inventory.csv with 3 rows, sorted by name, status needs_review.
A missing folder stops with an error instead of writing an empty inventory, so a typo can't look like a valid result.