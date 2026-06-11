"""Cross-platform diff reporter for the approval tests.

When a scenario fails we want to SEE the received-vs-approved diff. Preference order:

  1. VS Code   (`code -d <received> <approved>`)
  2. IntelliJ  (`idea diff <received> <approved>`)
  3. text diff (PythonNativeReporter) — always works, printed to stdout

The first GUI tool that is actually installed wins; if none is, the text diff is used, so
the suite behaves sensibly on every machine and in headless environments. In CI we report
quietly (no GUI, no diff spam) and just let the test fail.

GenericDiffReporter.is_working() resolves a bare command name on PATH and an absolute path
directly, so the launcher lists below are cross-platform: entries that don't exist on the
current OS simply report "not working" and are skipped. ReportWithVisualStudioCode adds the
Windows/macOS app-install locations that aren't on PATH.

This reporter is applied per-verify via Options.with_reporter() in the test, NOT through a
global default, because the pytest-approvaltests plugin resets the global default reporter
before every test.
"""

import os

from approvaltests.reporters.diff_tools import ReportWithVisualStudioCode
from approvaltests.reporters.first_working_reporter import FirstWorkingReporter
from approvaltests.reporters.generic_diff_reporter import GenericDiffReporter
from approvaltests.reporters.generic_diff_reporter_config import (
    GenericDiffReporterConfig,
)
from approvaltests.reporters.python_native_reporter import PythonNativeReporter
from approvaltests.reporters.report_quietly import ReportQuietly

# %s placeholders are substituted with the received/approved paths (GenericDiffReporter).
_VSCODE_ARGS = ["-d", "%s", "%s"]
_INTELLIJ_ARGS = ["diff", "%s", "%s"]

_VSCODE_LAUNCHERS = (
    "code",  # PATH: Linux / Windows / macOS when the CLI is installed
    "code-insiders",
    "/Applications/Visual Studio Code.app/Contents/Resources/app/bin/code",  # macOS app
)
_INTELLIJ_LAUNCHERS = (
    "idea",  # PATH: Toolbox shim, Linux/Windows launcher
    "idea.sh",  # Linux tarball install
    "/Applications/IntelliJ IDEA.app/Contents/MacOS/idea",  # macOS app
    "/Applications/IntelliJ IDEA CE.app/Contents/MacOS/idea",
)


def _gui_tool(name, launcher, args):
    return GenericDiffReporter(
        GenericDiffReporterConfig(name=name, path=launcher, extra_args=args)
    )


def diff_reporter():
    if os.environ.get("CI"):
        return ReportQuietly()

    chain = [_gui_tool("VSCode", p, _VSCODE_ARGS) for p in _VSCODE_LAUNCHERS]
    chain.append(ReportWithVisualStudioCode())  # Windows/macOS app-install locations
    chain += [_gui_tool("IntelliJ", p, _INTELLIJ_ARGS) for p in _INTELLIJ_LAUNCHERS]
    chain.append(PythonNativeReporter())  # always works: text diff to stdout
    return FirstWorkingReporter(*chain)
