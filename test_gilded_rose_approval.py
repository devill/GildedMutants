"""The ONE executable test, parametrized over scenario files.

Every scenario in APPROVED_DIR flows through this single test. The test id is the
scenario name, so failures point straight at the offending file. There are no
per-case test methods — adding a case means adding a file, not writing a test.

Each scenario's day-0 block is the starting state; days 1..N are the behaviour locked
in by the approved file. Run `coverage run -m pytest && coverage report` to confirm the
scenarios give 100% branch coverage of gilded_rose.py.

On failure the reporter is set explicitly on the Options (see approval_reporter): it opens
VS Code or IntelliJ if available, otherwise prints a text diff. The reporter is set
per-verify rather than globally because the pytest-approvaltests plugin resets the global
default reporter before each test.
"""

from pathlib import Path

import pytest
from approvaltests import Options, verify

from approval_reporter import diff_reporter
from gilded_rose_scenario import FixtureNamer, render, scenario_provider

APPROVED_DIR = Path(__file__).parent / "approved"


@pytest.mark.parametrize(
    "scenario",
    list(scenario_provider(APPROVED_DIR)),
    ids=lambda scenario: scenario.name(),
)
def test_gilded_rose_matches_approved(scenario):
    actual = render(scenario.items(), scenario.total_days())
    verify(
        actual,
        options=Options()
        .with_namer(FixtureNamer(scenario.name(), APPROVED_DIR))
        .with_reporter(diff_reporter()),
    )
