# GildedMutants

The [Gilded Rose refactoring kata](https://github.com/emilybache/GildedRose-Refactoring-Kata)
wired up as a hands-on exercise about a single lesson:

> **100% branch coverage is not the same as a safe test suite.**

`gilded_rose.py` is the unmodified legacy code. `test_gilded_rose_approval.py` is one
[approved-scenario](https://approvaltests.com/) test fed by the files in `approved/` — it
covers **every branch** of `gilded_rose.py`. Your job is to find out whether that coverage
actually means the tests are good.

## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

All commands below use `.venv/bin/...` so you don't have to activate the environment.

Sanity check — the suite should be green:

```bash
.venv/bin/python -m pytest -q test_gilded_rose_approval.py
```

---

## The exercise

### Step 1 — Measure branch coverage

```bash
.venv/bin/coverage run --branch --source=gilded_rose -m pytest -q test_gilded_rose_approval.py
.venv/bin/coverage report -m
.venv/bin/coverage html
open htmlcov/index.html
```

> **Run the coverage report, and look at the HTML report. What did you observe?**

### Step 2 — Try to break the code without breaking the tests

Edit `gilded_rose.py` — change a number, flip a comparison, tweak some arithmetic — then
run the suite and see whether it still passes:

```bash
.venv/bin/python -m pytest -q test_gilded_rose_approval.py
```

> **Try to find ways to break the code without breaking the tests.**

### Step 3 — Run the mutation testing tool

A mutation tester does Step 2 automatically: it makes hundreds of small code changes
("mutants") and runs the suite against each. A *killed* mutant is one your tests caught; a
*survived* mutant is one they missed.

IMPORTANT: Revert your changes first!

```bash
.venv/bin/cosmic-ray init cosmic-ray.toml session.sqlite   # enumerate the mutants
.venv/bin/cosmic-ray exec cosmic-ray.toml session.sqlite   # run the suite against each (~30s)
.venv/bin/cr-rate session.sqlite                           # headline survival rate
.venv/bin/cr-html  session.sqlite > mutation-report.html   # browsable report
open mutation-report.html
```

> **Run the mutation testing tool and look at the HTML report. What did you observe?**

### Step 4 — Close the gaps

> **Ask the AI agent to add tests that kill the remaining mutants.**

Then re-run Step 3 and watch the survival rate drop.

---

## Other commands

Run the kata's day-by-day fixture for N days (handy for eyeballing behaviour):

```bash
.venv/bin/python texttest_fixture.py 10
```
