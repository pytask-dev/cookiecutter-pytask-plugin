"""Register pytask hooks for {{ cookiecutter.package_name }}."""

from __future__ import annotations

from typing import Annotated
from typing import Final

import click
from msgspec import Meta
from pytask import Config
from pytask import ConfigSchema
from pytask import Option
from pytask import hookimpl

PLUGIN_NAMESPACE: Final = "{{ cookiecutter.__package_name }}"
EXAMPLE = Option[Annotated[int, Meta(ge=1, le=100)]](
    f"plugins.{PLUGIN_NAMESPACE}.example",
    default=10,
    help="Example option for {{ cookiecutter.package_name }}.",
    cli=click.Option(
        ["--{{ cookiecutter.__package_name | replace('_', '-') }}-example"],
        type=int,
    ),
)


@hookimpl
def pytask_register_config_options(schema: ConfigSchema) -> None:
    """Register configuration options for {{ cookiecutter.package_name }}."""
    schema.register(EXAMPLE)


@hookimpl
def pytask_parse_config(config: Config) -> None:
    """Read the validated option using its typed key."""
    # Replace this example hook with your plugin's runtime logic.
    _ = config[EXAMPLE]
