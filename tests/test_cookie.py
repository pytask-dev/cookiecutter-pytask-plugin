from __future__ import annotations

import shutil
import subprocess
import sys

import pytest

# The generated plugin targets pytask 0.8's schema-first configuration API.
# Install the unreleased core PR #1156 commit in the isolated test environment
# until pytask 0.8 is available from PyPI.
PYTASK_CORE_GIT = (
    "git+https://github.com/pytask-dev/pytask.git"
    "@20ee7faa789a48c5815afddf1ad8008e9f2d2da4"
)


@pytest.mark.end_to_end
def test_bake_project(cookies):
    major, minor = sys.version_info[:2]
    python_version = f"{major}.{minor}"

    result = cookies.bake(
        extra_context={
            "package_name": "pytask-matlab",
            "python_version": python_version,
        }
    )

    assert result.exit_code == 0
    assert result.exception is None
    assert result.project_path.name == "pytask-matlab"
    assert result.project_path.is_dir()


@pytest.mark.end_to_end
def test_remove_readthedocs(cookies):
    result = cookies.bake(extra_context={"add_readthedocs": "no"})

    rtd_config = result.project_path.joinpath(".readthedocs.yaml")
    readme = result.project_path.joinpath("README.md").read_text()

    assert result.exit_code == 0
    assert result.exception is None

    assert not rtd_config.exists()
    assert "readthedocs" not in readme


@pytest.mark.end_to_end
def test_remove_github_actions(cookies):
    result = cookies.bake(extra_context={"add_github_actions": "no"})

    ga_config = result.project_path.joinpath(".github", "workflows", "main.yml")
    readme = result.project_path.joinpath("README.md").read_text()

    assert result.exit_code == 0
    assert result.exception is None

    assert not ga_config.exists()
    assert "github/workflow/status" not in readme


@pytest.mark.end_to_end
def test_remove_license(cookies):
    result = cookies.bake(extra_context={"open_source_license": "Not open source"})

    license_ = result.project_path.joinpath("LICENSE")

    assert result.exit_code == 0
    assert result.exception is None

    assert not license_.exists()


@pytest.mark.end_to_end
@pytest.mark.parametrize("license_name", ["MIT", "Not open source"])
def test_install_generated_plugin(cookies, tmp_path, license_name):
    uv = shutil.which("uv")
    assert uv is not None
    result = cookies.bake(
        extra_context={
            "package_name": "pytask-template-check",
            "open_source_license": license_name,
        }
    )
    assert result.exit_code == 0
    project_path = tmp_path / "project"
    shutil.copytree(
        result.project_path, project_path, ignore=shutil.ignore_patterns(".git")
    )
    pyproject_path = project_path / "pyproject.toml"
    pyproject = pyproject_path.read_text()
    patched_pyproject = pyproject.replace(
        '"pytask>=0.8.0"', f'"pytask @ {PYTASK_CORE_GIT}"'
    )
    assert patched_pyproject != pyproject
    pyproject_path.write_text(patched_pyproject)
    wheel_dir = tmp_path / "dist"
    subprocess.run(  # noqa: S603
        (uv, "build", "--wheel", "--out-dir", str(wheel_dir)),
        cwd=project_path,
        check=True,
    )
    wheel = next(wheel_dir.glob("*.whl"))
    source = """
import json
from importlib import metadata

from click.testing import CliRunner
from pytask import cli

import pytask_template_check

entry_point, = metadata.entry_points(
    group="pytask", name="pytask_template_check"
)
assert entry_point.load().__name__ == "pytask_template_check.plugin"
assert metadata.version("pytask-template-check") == "0.1.0"
assert pytask_template_check.__version__ == metadata.version("pytask-template-check")

runner = CliRunner()
help_result = runner.invoke(cli, ["--help"])
assert help_result.exit_code == 0, help_result.output

build_help = runner.invoke(cli, ["build", "--help"])
assert build_help.exit_code == 0, build_help.output
assert "--pytask-template-check-example" in build_help.output

describe = runner.invoke(
    cli,
    [
        "config",
        "describe",
        "--plugin",
        "pytask_template_check",
        "--format",
        "json",
    ],
)
assert describe.exit_code == 0, describe.output
keys = [option["key"] for option in json.loads(describe.output)["options"]]
assert "plugins.pytask_template_check.example" in keys

show = runner.invoke(
    cli,
    [
        "config",
        "show",
        "plugins.pytask_template_check.example",
        "--override",
        "plugins.pytask_template_check.example=42",
        "--format",
        "json",
    ],
)
assert show.exit_code == 0, show.output
assert json.loads(show.output)["values"][0]["value"] == 42
"""
    subprocess.run(  # noqa: S603
        (
            uv,
            "run",
            "--no-project",
            "--isolated",
            "--python",
            sys.executable,
            "--with",
            str(wheel),
            "python",
            "-c",
            source,
        ),
        cwd=project_path,
        check=True,
    )
