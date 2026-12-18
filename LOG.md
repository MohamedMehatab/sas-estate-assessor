# sas-estate-assessor — learning log

One dated entry per week: what I built, the number I measured, what surprised me.

## 2026-12-04 — Week 0: environment setup
- Built: Python 3.14.10 (python.org), VS Code + ms-python.python, Claude Code CLI 2.1.337, 3 private repos, venv + smoke test — on a non-admin Mac.
- Measured: smoke test OK (claude-haiku-5-5, 20 in / 6 out tokens); 5 setup issues fixed (python3 -> Apple 3.9, stale shell, `code` not on PATH, certifi via user-level SSL_CERT_FILE, KPMG git email -> includeIf personal identity for ~/code).
- Surprised: PATH order decides which binary runs; git stamps the configured email permanently, so identity must be set before the first commit.

2026-12-17: Drills D1–D7, 8a–8b done; loans.py finished (total_balance skips None, count_by_status, main loops over products found in data).
Learned: return after the loop, continue to skip, dict overwrites duplicates silently, convert text before maths.
Next: test_loans.py (3 pytest tests), then the inventory lab and the Week 1 exit check.

Later: inventory lab done (2 rows matched, predicted claims.sas row, missing-folder error explained).
Lesson: data values must match exactly (needs_review); a loud error beats a believable wrong result.
Next: Claude Code suggest-only review of loans.py, then the timed rewrite + closed-book checks.

Claude Code review (suggest-only), 5 suggestions:
1 reject: fixed product list would silently miss new products; data-driven loop kept.
2 reject: print format is for people, nothing downstream depends on it.
3 reject: .get("balance") would turn a missing column into silent zero totals; KeyError is the right failure.
4 reject: same behaviour, style only.
5 partial: header filename fixed; other comments intentionally skipped.