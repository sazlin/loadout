import tomllib
from pathlib import Path

from loadout import __version__

REPO = Path(__file__).resolve().parent.parent
RELEASE = "0.143.0"


def test_version_is_semver():
    parts = __version__.split(".")
    assert len(parts) == 3
    assert all(p.isdigit() for p in parts)


def test_version_is_0_143_0():
    assert __version__ == RELEASE


def test_changelog_has_0_143_0_heading():
    headings = [line for line in (REPO / "CHANGELOG.md").read_text().splitlines() if line.startswith("## ")]
    assert f"## {RELEASE}" in headings


def test_changelog_keeps_0_135_0_heading():
    headings = [line for line in (REPO / "CHANGELOG.md").read_text().splitlines() if line.startswith("## ")]
    assert headings.index("## 0.143.0") < headings.index("## 0.142.0") < headings.index("## 0.141.0") < headings.index("## 0.140.0") < headings.index("## 0.139.0") < headings.index("## 0.138.0") < headings.index("## 0.137.0") < headings.index("## 0.136.0") < headings.index("## 0.135.0") < headings.index("## 0.134.0") < headings.index("## 0.133.0") < headings.index("## 0.132.0") < headings.index("## 0.131.0") < headings.index("## 0.130.0") < headings.index("## 0.129.0") < headings.index("## 0.128.0") < headings.index("## 0.127.0") < headings.index("## 0.126.0") < headings.index("## 0.125.0") < headings.index("## 0.124.0") < headings.index("## 0.123.0") < headings.index("## 0.122.0") < headings.index("## 0.121.0") < headings.index("## 0.120.0") < headings.index("## 0.119.0") < headings.index("## 0.118.0") < headings.index("## 0.117.0") < headings.index("## 0.116.0") < headings.index("## 0.115.0") < headings.index("## 0.114.0") < headings.index("## 0.113.0") < headings.index("## 0.112.0")


def test_pyproject_version_is_0_127_0():
    data = tomllib.loads((REPO / "pyproject.toml").read_text())
    assert data["project"]["version"] == RELEASE


def test_uv_lock_loadout_version_is_0_127_0():
    packages = tomllib.loads((REPO / "uv.lock").read_text())["package"]
    loadout = next(pkg for pkg in packages if pkg["name"] == "loadout")
    assert loadout["version"] == RELEASE