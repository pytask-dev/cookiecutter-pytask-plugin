"""Register pytask hooks for {{ cookiecutter.package_name }}."""

from __future__ import annotations

from typing import Final

import click
from pytask import CliOption
from pytask import ConfigSchema
from pytask import LegacyConfigDict
from pytask import OptionKey
from pytask import PluginConfigView
from pytask import hookimpl

PLUGIN_NAMESPACE: Final = "{{ cookiecutter.__package_name }}"
EXAMPLE: Final[OptionKey[int]] = OptionKey("example", namespace=PLUGIN_NAMESPACE)


@hookimpl
def pytask_config_schema(schema: ConfigSchema) -> None:
    """Register configuration options for {{ cookiecutter.package_name }}."""
    # Replace this example option with your plugin's options. Declaring it in the
    # schema keeps configuration files, -O overrides, and the CLI in sync.
    plugin_schema = schema.for_plugin(PLUGIN_NAMESPACE)
    plugin_schema.add_option(
        "example",
        type=click.IntRange(1, 100),
        default=10,
        help="Example option for {{ cookiecutter.package_name }}.",
        cli=CliOption(
            "--{{ cookiecutter.__package_name | replace('_', '-') }}-example",
            metavar="INTEGER",
        ),
    )


@hookimpl
def pytask_parse_config(config: LegacyConfigDict) -> None:
    """Read the validated option through a typed plugin configuration view."""
    # Replace this example hook with your plugin's runtime logic.
    view: PluginConfigView = config.for_plugin(PLUGIN_NAMESPACE)
    _ = view.get_value(EXAMPLE)
