from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

_ROOT = Path(__file__).resolve().parents[1]
_HOOK_REPO_RE = re.compile(r"^\s*-\s+repo:\s+(\S+)")
_HOOK_REV_RE = re.compile(r"^\s*rev:\s+(\S+)")


def _pre_commit_revs(path):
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
    root_revs = _pre_commit_revs(_ROOT / ".pre-commit-config.yaml")
    template_revs = _pre_commit_revs(
        _ROOT / "{{cookiecutter.package_name}}" / ".pre-commit-config.yaml"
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
def test_generated_plugin_documents_diagnostics_guidance(cookies):
    result = cookies.bake(extra_context={"package_name": "pytask-diagnostics-check"})

    assert result.exit_code == 0
    assert result.exception is None

    plugin = result.project_path.joinpath(
        "src", "pytask_diagnostics_check", "plugin.py"
    ).read_text(encoding="utf-8")

    assert "pytask_log_session_header" in plugin
    assert "plain-text" in plugin
    assert "None" in plugin
    assert "Older pytask versions ignore the return value" in plugin
    assert "logging" in plugin
    assert "module-level logger" in plugin
    assert "--show-capture" in plugin
    assert "--log-cli" in plugin
    assert "raise ... from error" in plugin
    assert "--tb" in plugin
    assert "Rich" in plugin
    assert "print(" not in plugin


@pytest.mark.end_to_end
def test_generated_plugin_imports_without_output(cookies, tmp_path):
    result = cookies.bake(extra_context={"package_name": "pytask-diagnostics-check"})

    assert result.exit_code == 0
    assert result.exception is None

    project_path = tmp_path / "project"
    shutil.copytree(
        result.project_path, project_path, ignore=shutil.ignore_patterns(".git")
    )
    plugin_path = project_path / "src" / "pytask_diagnostics_check" / "plugin.py"
    source = (
        "import importlib.util\n"
        "import sys\n"
        "spec = importlib.util.spec_from_file_location("
        "'generated_plugin', sys.argv[1])\n"
        "module = importlib.util.module_from_spec(spec)\n"
        "spec.loader.exec_module(module)\n"
    )
    completed = subprocess.run(  # noqa: S603
        (sys.executable, "-c", source, str(plugin_path)),
        cwd=project_path,
        capture_output=True,
        text=True,
        check=False,
    )

    assert completed.returncode == 0, completed.stderr
    assert completed.stdout == ""
    assert completed.stderr == ""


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
    wheel_dir = tmp_path / "dist"
    subprocess.run(  # noqa: S603
        (uv, "build", "--wheel", "--out-dir", str(wheel_dir)),
        cwd=project_path,
        check=True,
    )
    wheel = next(wheel_dir.glob("*.whl"))
    source = """
from importlib import metadata
from pytask import cli
from click.testing import CliRunner
import pytask_template_check

entry_point, = metadata.entry_points(
    group="pytask", name="pytask_template_check"
)
assert entry_point.load().__name__ == "pytask_template_check.plugin"
assert metadata.version("pytask-template-check") == "0.1.0"
assert pytask_template_check.__version__ == metadata.version("pytask-template-check")
assert CliRunner().invoke(cli, ["--help"]).exit_code == 0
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
