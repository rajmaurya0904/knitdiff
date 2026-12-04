"""Tests for knitdiff package import and structure."""

import knitdiff


def test_import_knitdiff() -> None:
    """Verify that the knitdiff package can be imported successfully."""
    assert knitdiff.__version__ is not None
    assert isinstance(knitdiff.__version__, str)
