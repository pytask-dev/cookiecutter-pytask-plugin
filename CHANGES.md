# Changes

This is a record of all past cookiecutter-pytask-plugin releases and what went into them
in reverse chronological order.

## Unreleased

- {pull}`68` updates generated plugins to the schema-first configuration and CLI API
  from pytask 0.8 using `schema.for_plugin(...)` with relative keys, typed `OptionKey`
  and `PluginConfigView` access, and `CliOption` metadata. Generated plugins require
  `pytask>=0.8.0` and use canonical `[tool.pytask]` configuration.
- {pull}`59` migrates generated plugin metadata to `pyproject.toml`, removes redundant
  `setup.cfg` files, and provides an importable plugin hook module. Generated plugins
  use `uv_build` and a static initial version of `0.1.0` instead of SCM versioning.
- {pull}`59` requires Python 3.11 or newer for the template and generated projects.

## 1.1.0 - 2023-01-06

- {pull}`2` fixes the readme.
- {pull}`4` skips concurrent CI builds.
- {pull}`5` deprecates Python 3.6 and adds support for Python 3.10.
- {pull}`10` modernizes the template.

## 1.0.0 - 2022-01-14

- {pull}`1` converts the template to a cookiecutter.
