# cookiecutter-pytask-plugin

[![MIT license](https://img.shields.io/github/license/pytask-dev/cookiecutter-pytask-plugin)](https://github.com/pytask-dev/cookiecutter-pytask-plugin)
[![image](https://readthedocs.org/projects/cookiecutter-pytask-plugin/badge/?version=latest)](https://cookiecutter-pytask-plugin.readthedocs.io/en/latest)
[![image](https://img.shields.io/github/actions/workflow/status/pytask-dev/cookiecutter-pytask-plugin/main.yml?branch=main)](https://github.com/pytask-dev/cookiecutter-pytask-plugin/actions?query=branch%3Amain)
[![image](https://codecov.io/gh/pytask-dev/cookiecutter-pytask-plugin/branch/main/graph/badge.svg)](https://codecov.io/gh/pytask-dev/cookiecutter-pytask-plugin)
[![pre-commit.ci status](https://results.pre-commit.ci/badge/github/pytask-dev/cookiecutter-pytask-plugin/main.svg)](https://results.pre-commit.ci/latest/github/pytask-dev/cookiecutter-pytask-plugin/main)
[![code style: ruff](https://img.shields.io/badge/code%20style-ruff-261230.svg)](https://github.com/astral-sh/ruff)

This repository contains a minimal cookiecutter template for a plugin for
[pytask](https://github.com/pytask-dev/pytask) .

## Usage

First, install cookiecutter.

```console
$ pip install cookiecutter
```

Then, set up the template for the new plugin with

```console
$ cookiecutter https://github.com/pytask-dev/cookiecutter-pytask-plugin
```

Generated plugins require pytask 0.8 or newer and demonstrate schema-first configuration
and CLI options via `schema.for_plugin(...)`, typed `OptionKey`/`PluginConfigView`
access, and `CliOption`.

## FAQ

Q: Why are the source files nested in `src/<{{ cookiecutter.__package_name }}>`?

A: This is called the src layout. This
[article by Hynek Schlawack](https://hynek.me/articles/testing-packaging/) discusses the
advantages of this layout in detail.

## Changes

Consult the
[release notes](https://cookiecutter-pytask-plugin.readthedocs.io/en/latest/changelog.html)
to find out about what is new.
