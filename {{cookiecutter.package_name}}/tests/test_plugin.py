from __future__ import annotations

from pytask import ConfigSchema
from pytask import OptionKey

from {{ cookiecutter.__package_name }} import plugin


def test_plugin_registers_canonical_option():
    schema = ConfigSchema()
    plugin.pytask_config_schema(schema)

    key = "plugins.{{ cookiecutter.__package_name }}.example"
    spec = schema.get(key)
    assert spec is not None
    assert spec.default == 10
    assert spec.plugin == "{{ cookiecutter.__package_name }}"
    assert spec.commands == ("*",)
    assert spec.cli is not None
    assert OptionKey("example", namespace="{{ cookiecutter.__package_name }}") == key
