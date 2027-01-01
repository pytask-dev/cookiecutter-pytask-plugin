# Changes

This is a record of all past cookiecutter-pytask-plugin releases and what went into them
in reverse chronological order.

## Unreleased

- [#68](https://github.com/pytask-dev/cookiecutter-pytask-plugin/pull/68) updates the configuration registration API and deprecated aliases.

- [#68](https://github.com/pytask-dev/cookiecutter-pytask-plugin/pull/68) updates generated plugins to the schema-first configuration and CLI API
  from pytask 0.8 using `schema.register(EXAMPLE)`, typed `Option[T]`
  access, and `click.Option` metadata. Generated plugins require
  `pytask>=0.8.0` and use canonical `[tool.pytask]` configuration.

- [#71](https://github.com/pytask-dev/cookiecutter-pytask-plugin/pull/71) raises the
  minimum supported pytask version to 0.7.0.
- [#59](https://github.com/pytask-dev/cookiecutter-pytask-plugin/pull/59) migrates generated plugin metadata to `pyproject.toml`, removes redundant
  `setup.cfg` files, and provides an importable plugin hook module. Generated plugins
  use `uv_build` and a static initial version of `0.1.0` instead of SCM versioning.
- [#59](https://github.com/pytask-dev/cookiecutter-pytask-plugin/pull/59) requires Python 3.11 or newer for the template and generated projects.

## 1.1.0 - 2023-01-06

- [#2](https://github.com/pytask-dev/cookiecutter-pytask-plugin/pull/2) fixes the readme.
- [#4](https://github.com/pytask-dev/cookiecutter-pytask-plugin/pull/4) skips concurrent CI builds.
- [#5](https://github.com/pytask-dev/cookiecutter-pytask-plugin/pull/5) deprecates Python 3.6 and adds support for Python 3.10.
- [#10](https://github.com/pytask-dev/cookiecutter-pytask-plugin/pull/10) modernizes the template.

## 1.0.0 - 2022-01-14

- [#1](https://github.com/pytask-dev/cookiecutter-pytask-plugin/pull/1) converts the template to a cookiecutter.
