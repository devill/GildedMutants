# GildedMutants — approved-scenario tests + a mutation-testing demonstration

Copied from `GildedRose-Refactoring-Kata/python`. `gilded_rose.py` is the unmodified
legacy implementation.

## Gates

- `python -m pytest -q test_gilded_rose_approval.py` — the suite (13 pass).
- `python -m coverage run --branch --source=gilded_rose -m pytest ... && coverage report`
  — 100%, 0 BrPart.
- cosmic-ray (config in `cosmic-ray.toml`) — `init` → `exec` → `cr-rate` reports ~10.8%
  survival. cosmic-ray is compatible because it runs the test command as a **subprocess**
  pytest. (mutmut 3.x is *not*: it drives pytest in-process and repeatedly in one process,
  which breaks ApprovalTests' per-test identity tracking.)

`Conjured` items are intentionally not covered: the legacy code has no special handling
for them, and implementing Conjured is the kata's exercise.
