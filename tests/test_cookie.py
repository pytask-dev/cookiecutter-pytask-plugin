from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

import pytest

# The generated plugin targets pytask 0.8's schema-first configuration API.
# Outside the local core checkout, CI can install the unreleased core commit
# until pytask 0.8 is available from PyPI.
PYTASK_CORE_GIT = (
    "git+https://github.com/pytask-dev/pytask.git"
    "@05ae56c3a4f6d1525077a54c2f5ca7a39e707bed"
)
ROOT = Path(__file__).resolve().parents[1]


def _pytask_core_requirement() -> str:
    """Use a local checkout when requested, otherwise test the pinned core revision."""
    configured = os.environ.get("PYTASK_CORE_PATH")
    if configured:
        return Path(configured).resolve().as_uri()
    return PYTASK_CORE_GIT


_HOOK_REPO_RE = re.compile(r"^\s*-\s+repo:\s+(\S+)")
_HOOK_REV_RE = re.compile(r"^\s*rev:\s+(\S+)")


def _pre_commit_revs(path):
    """Read the pinned revision of each remote hook repository."""
    revs = {}
    repo = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if match := _HOOK_REPO_RE.match(line):
            repo = match.group(1)
        elif (match := _HOOK_REV_RE.match(line)) and repo not in (
            None,
            "local",
            "meta",
        ):
            revs[repo] = match.group(1)
    return revs


def test_template_pre_commit_hooks_match_root():
    """Keep shared hook versions aligned with the template repository."""
    root_revs = _pre_commit_revs(ROOT / ".pre-commit-config.yaml")
    template_revs = _pre_commit_revs(
        ROOT / "{{cookiecutter.package_name}}" / ".pre-commit-config.yaml"
    )
    shared = root_revs.keys() & template_revs.keys()
    assert shared
    mismatches = {
        repo: (root_revs[repo], template_revs[repo])
        for repo in shared
        if root_revs[repo] != template_revs[repo]
    }
    assert mismatches == {}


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
def test_generated_wheel_requires_pytask_0_8(cookies, tmp_path):
    """Check the published dependency before substituting the development build."""
    uv = shutil.which("uv")
    assert uv is not None
    result = cookies.bake(extra_context={"package_name": "pytask-template-meta"})
    assert result.exit_code == 0
    project_path = tmp_path / "project"
    shutil.copytree(
        result.project_path, project_path, ignore=shutil.ignore_patterns(".git")
    )
    wheel_dir = tmp_path / "dist"
    subprocess.run(  # noqa: S603
        (uv, "build", "--wheel", "--out-dir", str(wheel_dir)),
        cwd=project_path,
        check=True,
    )
    wheel = next(wheel_dir.glob("*.whl"))
    with zipfile.ZipFile(wheel) as archive:
        metadata_name = next(
            name for name in archive.namelist() if name.endswith(".dist-info/METADATA")
        )
        metadata = archive.read(metadata_name).decode("utf-8")
    assert "Requires-Dist: pytask>=0.8.0" in metadata


@pytest.mark.end_to_end
@pytest.mark.parametrize("license_name", ["MIT", "Not open source"])
def test_install_generated_plugin(cookies, tmp_path, license_name):
    """Install a generated plugin and exercise its CLI and configuration schema."""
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
    core_requirement = _pytask_core_requirement()
    patched_pyproject = pyproject.replace(
        '"pytask>=0.8.0"', f'"pytask @ {core_requirement}"'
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
import tempfile
from importlib import metadata
from pathlib import Path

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
options = json.loads(describe.output)["options"]
assert [option["key"] for option in options] == [
    "plugins.pytask_template_check.example"
]
assert options[0]["commands"] == ["*"]
assert options[0]["plugin"] == "pytask_template_check"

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

with tempfile.TemporaryDirectory() as directory:
    config_path = Path(directory) / "pyproject.toml"
    config_path.write_text(
        "[tool.pytask.plugins.pytask_template_check]\\nexample = 25\\n"
    )
    configured = runner.invoke(
        cli,
        [
            "config",
            "show",
            "plugins.pytask_template_check.example",
            "--config",
            str(config_path),
            "--format",
            "json",
        ],
    )
    assert configured.exit_code == 0, configured.output
    assert json.loads(configured.output)["values"][0]["value"] == 25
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
