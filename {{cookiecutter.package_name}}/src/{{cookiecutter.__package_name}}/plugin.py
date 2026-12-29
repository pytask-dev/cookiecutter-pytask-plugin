"""Register pytask hooks for {{ cookiecutter.package_name }}."""

from __future__ import annotations

from typing import Final

import click
from pytask import CliOption
from pytask import Config
from pytask import ConfigSchema
from pytask import Option
from pytask import hookimpl

PLUGIN_NAMESPACE: Final = "{{ cookiecutter.__package_name }}"
EXAMPLE = Option[int](
    f"plugins.{PLUGIN_NAMESPACE}.example",
    type=click.IntRange(1, 100),
    default=10,
    help="Example option for {{ cookiecutter.package_name }}.",
    cli=CliOption(
        "--{{ cookiecutter.__package_name | replace('_', '-') }}-example",
        metavar="INTEGER",
    ),
)


@hookimpl
def pytask_config_schema(schema: ConfigSchema) -> None:
    """Register configuration options for {{ cookiecutter.package_name }}."""
    schema.register(EXAMPLE)


@hookimpl
def pytask_parse_config(config: Config) -> None:
    """Read the validated option using its typed key."""
    # Replace this example hook with your plugin's runtime logic.
    _ = config[EXAMPLE]
