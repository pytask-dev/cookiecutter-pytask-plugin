from __future__ import annotations

from pytask import ExitCode
from pytask import build

from {{ cookiecutter.__package_name }} import plugin


def test_plugin_registers_canonical_option(tmp_path):
    session = build(paths=tmp_path)
    assert session.exit_code == ExitCode.OK
    assert session.config[plugin.EXAMPLE] == 10


def test_invalid_example_is_rejected(tmp_path):
    session = build(paths=tmp_path, **{plugin.EXAMPLE.key: 101})
    assert session.exit_code == ExitCode.CONFIGURATION_FAILED
