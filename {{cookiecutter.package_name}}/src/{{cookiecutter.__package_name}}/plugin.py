"""Register pytask hooks for {{ cookiecutter.package_name }}."""

from __future__ import annotations

from typing import Any

import click
from pytask import CliOption
from pytask import hookimpl


@hookimpl
def pytask_config_schema(schema: Any) -> None:
    """Register configuration options for {{ cookiecutter.package_name }}."""
    # Replace this example option with your plugin's options. Declaring it in the
    # schema keeps configuration files, -O overrides, and the CLI in sync.
    schema.add_option(
        "plugins.{{ cookiecutter.__package_name }}.example",
        type=click.IntRange(1, 100),
        default=10,
        help="Example option for {{ cookiecutter.package_name }}.",
        plugin="{{ cookiecutter.__package_name }}",
        commands=("build",),
        cli=CliOption(
            "--{{ cookiecutter.__package_name | replace('_', '-') }}-example",
            metavar="INTEGER",
        ),
    )
