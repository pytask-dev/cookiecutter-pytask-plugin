# {{ cookiecutter.package_name }}

{% if cookiecutter.add_github_actions == "yes"
%}[![image](https://img.shields.io/github/actions/workflow/status/{{
cookiecutter.github_username }}/{{ cookiecutter.package_name
}}/main.yml?branch=main)](https://github.com/{{ cookiecutter.github_username }}/{{
cookiecutter.package_name }}/actions?query=branch%3Amain) {% endif %} {% if
cookiecutter.add_readthedocs == "yes" %}[![image](https://readthedocs.org/projects/{{
cookiecutter.package_name | replace("_", "-") }}/badge/?version=stable)](https://{{
cookiecutter.package_name | replace("_", "-") }}.readthedocs.io/en/stable/?badge=stable)
{% endif %} {% if cookiecutter.add_codecov == "yes"
%}[![image](https://codecov.io/gh/{{ cookiecutter.github_username }}/{{
cookiecutter.package_name }}/branch/main/graph/badge.svg)](https://codecov.io/gh/{{
cookiecutter.github_username }}/{{ cookiecutter.package_name }}) {% endif %}
[![pre-commit.ci status](https://results.pre-commit.ci/badge/github/{{
cookiecutter.github_username }}/{{ cookiecutter.package_name
}}/main.svg)](https://results.pre-commit.ci/latest/github/{{
cookiecutter.github_username }}/{{ cookiecutter.package_name }}/main)
[![code style: ruff](https://img.shields.io/badge/code%20style-ruff-261230.svg)](https://github.com/astral-sh/ruff)


## Installation

{{ cookiecutter.package_name }} is available on [PyPI](https://pypi.org/project/{{
cookiecutter.package_name }}). Install it with

```console
$ pip install {{ cookiecutter.package_name }}
```

## Configuration

The generated plugin registers an example schema-first option with
`schema.for_plugin("{{ cookiecutter.__package_name }}")` and `CliOption`. Configure the
canonical option in `pyproject.toml`

```toml
[tool.pytask.plugins.{{ cookiecutter.__package_name }}]
example = 20
```

or pass it to `pytask build`

```console
$ pytask build --{{ cookiecutter.__package_name | replace("_", "-") }}-example 20
```

Inspect the registered schema with

```console
$ pytask config describe --plugin {{ cookiecutter.__package_name }}
```

The plugin reads the typed value with `OptionKey` and `PluginConfigView`. Replace the
example option and hook with your plugin's configuration and runtime logic.

## Changes

Consult the [release notes](CHANGELOG.md) to find out about what is new.
