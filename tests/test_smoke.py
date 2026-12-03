"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import knitdiff


def test_version_is_set() -> None:
    assert knitdiff.__version__
