# sas-estate-assessor — learning log

One dated entry per week: what I built, the number I measured, what surprised me.

## 2026-12-04 — Week 0: environment setup
- Built: Python 3.14.10 (python.org), VS Code + ms-python.python, Claude Code CLI 2.1.337, 3 private repos, venv + smoke test — on a non-admin Mac.
- Measured: smoke test OK (claude-haiku-5-5, 20 in / 6 out tokens); 5 setup issues fixed (python3 -> Apple 3.9, stale shell, `code` not on PATH, certifi via user-level SSL_CERT_FILE, KPMG git email -> includeIf personal identity for ~/code).
- Surprised: PATH order decides which binary runs; git stamps the configured email permanently, so identity must be set before the first commit.

2026-12-17: Drills D1–D7, 8a–8b done; loans.py finished (total_balance skips None, count_by_status, main loops over products found in data).
Learned: return after the loop, continue to skip, dict overwrites duplicates silently, convert text before maths.
Next: test_loans.py (3 pytest tests), then the inventory lab and the Week 1 exit check.