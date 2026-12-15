"""NOTEBOOKLM_NO_UPDATE_CHECK skips every PyPI version lookup."""

import urllib.request

import pytest

from notebooklm_tools.cli import utils as cli_utils
from notebooklm_tools.mcp.tools import server as mcp_server
from notebooklm_tools.utils.versioning import update_check_disabled


@pytest.mark.parametrize(
    ("value", "expected"),
    [(None, False), ("", False), ("0", False), ("false", False), ("1", True), ("true", True)],
)
def test_update_check_disabled(monkeypatch, value, expected):
    if value is None:
        monkeypatch.delenv("NOTEBOOKLM_NO_UPDATE_CHECK", raising=False)
    else:
        monkeypatch.setenv("NOTEBOOKLM_NO_UPDATE_CHECK", value)
    assert update_check_disabled() is expected


def test_opt_out_sends_no_request(monkeypatch):
    monkeypatch.setenv("NOTEBOOKLM_NO_UPDATE_CHECK", "1")

    def no_network(*args, **kwargs):
        pytest.fail("must not contact PyPI")

    monkeypatch.setattr(urllib.request, "urlopen", no_network)

    assert cli_utils._fetch_latest_version() is None
    assert mcp_server._fetch_latest_pypi_version() is None
