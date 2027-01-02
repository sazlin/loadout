"""Contracts for published CHANGELOG slices `loadout update` prints."""

from pathlib import Path

from loadout.update import _slice_sections

REPO = Path(__file__).resolve().parent.parent


def test_v0_15_0_slice_from_v0_14_0_includes_playwright_cli() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.14.0", "v0.15.0")

    assert "playwright-cli" in notes
    assert "## 0.13.0" not in notes


def test_v0_17_0_slice_from_v0_16_0_includes_release_notes() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.16.0", "v0.17.0")

    assert "stripe" in notes
    assert "pr_review_harness" in notes
    assert "playwright-e2e" in notes
    assert "## 0.16.0" not in notes


def test_slice_from_v0_50_0_to_v0_51_0_is_only_0_51_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.50.0", "v0.51.0")

    assert notes.strip() == "## 0.51.0"
    assert "## 0.49.0" not in notes
    assert "## 0.50.0" not in notes


def test_slice_from_v0_52_0_to_v0_53_0_is_only_0_53_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.52.0", "v0.53.0")

    assert notes.strip() == "## 0.53.0"
    assert "## 0.49.0" not in notes
    assert "## 0.50.0" not in notes
    assert "## 0.51.0" not in notes
    assert "## 0.52.0" not in notes


def test_slice_from_v0_53_0_to_v0_54_0_includes_tailscale() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.53.0", "v0.54.0")

    assert "tailscale" in notes
    assert "## 0.53.0" not in notes


def test_slice_from_v0_54_0_to_v0_55_0_includes_migration_runner() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.54.0", "v0.55.0")

    assert "migration-runner" in notes
    assert "db-migrations" in notes
    assert "## 0.54.0" not in notes


def test_slice_from_v0_55_0_to_v0_56_0_is_only_0_56_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.55.0", "v0.56.0")

    assert notes.strip() == "## 0.56.0"
    assert "## 0.54.0" not in notes
    assert "## 0.55.0" not in notes


def test_slice_from_v0_56_0_to_v0_57_0_includes_release_notes() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.56.0", "v0.57.0")

    assert "repo-conventions" in notes
    assert "orca-native-worktree" in notes
    assert "## 0.56.0" not in notes


def test_slice_from_v0_57_0_to_v0_58_0_is_only_0_58_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.57.0", "v0.58.0")

    assert notes.strip() == "## 0.58.0"
    assert "## 0.55.0" not in notes
    assert "## 0.56.0" not in notes
    assert "## 0.57.0" not in notes


def test_slice_from_v0_58_0_to_v0_59_0_is_only_0_59_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.58.0", "v0.59.0")

    assert notes.strip() == "## 0.59.0"
    assert "## 0.56.0" not in notes
    assert "## 0.57.0" not in notes
    assert "## 0.58.0" not in notes


def test_slice_from_v0_59_0_to_v0_60_0_is_only_0_60_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.59.0", "v0.60.0")

    assert notes.strip() == "## 0.60.0"
    assert "## 0.56.0" not in notes
    assert "## 0.57.0" not in notes
    assert "## 0.58.0" not in notes
    assert "## 0.59.0" not in notes


def test_slice_from_v0_60_0_to_v0_61_0_is_only_0_61_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.60.0", "v0.61.0")

    assert notes.strip() == "## 0.61.0"
    assert "## 0.56.0" not in notes
    assert "## 0.57.0" not in notes
    assert "## 0.58.0" not in notes
    assert "## 0.59.0" not in notes
    assert "## 0.60.0" not in notes


def test_slice_from_v0_61_0_to_v0_62_0_is_only_0_62_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.61.0", "v0.62.0")

    assert notes.strip() == "## 0.62.0"
    assert "## 0.56.0" not in notes
    assert "## 0.57.0" not in notes
    assert "## 0.58.0" not in notes
    assert "## 0.59.0" not in notes
    assert "## 0.60.0" not in notes
    assert "## 0.61.0" not in notes


def test_slice_from_v0_62_0_to_v0_63_0_is_only_0_63_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.62.0", "v0.63.0")

    assert notes.strip() == "## 0.63.0"
    assert "## 0.56.0" not in notes
    assert "## 0.57.0" not in notes
    assert "## 0.58.0" not in notes
    assert "## 0.59.0" not in notes
    assert "## 0.60.0" not in notes
    assert "## 0.61.0" not in notes
    assert "## 0.62.0" not in notes


def test_slice_from_v0_63_0_to_v0_64_0_is_only_0_64_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.63.0", "v0.64.0")

    assert notes.strip() == "## 0.64.0"
    assert "## 0.56.0" not in notes
    assert "## 0.57.0" not in notes
    assert "## 0.58.0" not in notes
    assert "## 0.59.0" not in notes
    assert "## 0.60.0" not in notes
    assert "## 0.61.0" not in notes
    assert "## 0.62.0" not in notes
    assert "## 0.63.0" not in notes


def test_slice_from_v0_64_0_to_v0_65_0_is_only_0_65_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.64.0", "v0.65.0")

    assert notes.strip() == "## 0.65.0"
    assert "## 0.56.0" not in notes
    assert "## 0.57.0" not in notes
    assert "## 0.58.0" not in notes
    assert "## 0.59.0" not in notes
    assert "## 0.60.0" not in notes
    assert "## 0.61.0" not in notes
    assert "## 0.62.0" not in notes
    assert "## 0.63.0" not in notes
    assert "## 0.64.0" not in notes


def test_slice_from_v0_65_0_to_v0_66_0_is_only_0_66_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.65.0", "v0.66.0")

    assert notes.strip() == "## 0.66.0"
    assert "## 0.56.0" not in notes
    assert "## 0.57.0" not in notes
    assert "## 0.58.0" not in notes
    assert "## 0.59.0" not in notes
    assert "## 0.60.0" not in notes
    assert "## 0.61.0" not in notes
    assert "## 0.62.0" not in notes
    assert "## 0.63.0" not in notes
    assert "## 0.64.0" not in notes
    assert "## 0.65.0" not in notes


def test_slice_from_v0_66_0_to_v0_67_0_is_only_0_67_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.66.0", "v0.67.0")

    assert notes.strip() == "## 0.67.0"
    assert "## 0.56.0" not in notes
    assert "## 0.57.0" not in notes
    assert "## 0.58.0" not in notes
    assert "## 0.59.0" not in notes
    assert "## 0.60.0" not in notes
    assert "## 0.61.0" not in notes
    assert "## 0.62.0" not in notes
    assert "## 0.63.0" not in notes
    assert "## 0.64.0" not in notes
    assert "## 0.65.0" not in notes
    assert "## 0.66.0" not in notes


def test_slice_from_v0_67_0_to_v0_68_0_is_only_0_68_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.67.0", "v0.68.0")

    assert notes.strip() == "## 0.68.0"
    assert "## 0.56.0" not in notes
    assert "## 0.57.0" not in notes
    assert "## 0.58.0" not in notes
    assert "## 0.59.0" not in notes
    assert "## 0.60.0" not in notes
    assert "## 0.61.0" not in notes
    assert "## 0.62.0" not in notes
    assert "## 0.63.0" not in notes
    assert "## 0.64.0" not in notes
    assert "## 0.65.0" not in notes
    assert "## 0.66.0" not in notes
    assert "## 0.67.0" not in notes


def test_slice_from_v0_68_0_to_v0_69_0_is_only_0_69_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.68.0", "v0.69.0")

    assert notes.strip() == "## 0.69.0"
    assert "## 0.56.0" not in notes
    assert "## 0.57.0" not in notes
    assert "## 0.58.0" not in notes
    assert "## 0.59.0" not in notes
    assert "## 0.60.0" not in notes
    assert "## 0.61.0" not in notes
    assert "## 0.62.0" not in notes
    assert "## 0.63.0" not in notes
    assert "## 0.64.0" not in notes
    assert "## 0.65.0" not in notes
    assert "## 0.66.0" not in notes
    assert "## 0.67.0" not in notes
    assert "## 0.68.0" not in notes


def test_slice_from_v0_69_0_to_v0_70_0_is_only_0_70_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.69.0", "v0.70.0")

    assert notes.strip() == "## 0.70.0"
    assert "## 0.56.0" not in notes
    assert "## 0.57.0" not in notes
    assert "## 0.58.0" not in notes
    assert "## 0.59.0" not in notes
    assert "## 0.60.0" not in notes
    assert "## 0.61.0" not in notes
    assert "## 0.62.0" not in notes
    assert "## 0.63.0" not in notes
    assert "## 0.64.0" not in notes
    assert "## 0.65.0" not in notes
    assert "## 0.66.0" not in notes
    assert "## 0.67.0" not in notes
    assert "## 0.68.0" not in notes
    assert "## 0.69.0" not in notes


def test_slice_from_v0_70_0_to_v0_71_0_is_only_0_71_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.70.0", "v0.71.0")

    assert notes.strip() == "## 0.71.0"


def test_slice_from_v0_71_0_to_v0_72_0_is_only_0_72_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.71.0", "v0.72.0")

    assert notes.strip() == "## 0.72.0"


def test_slice_from_v0_72_0_to_v0_73_0_is_only_0_73_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.72.0", "v0.73.0")

    assert notes.strip() == "## 0.73.0"


def test_slice_from_v0_73_0_to_v0_74_0_is_only_0_74_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.73.0", "v0.74.0")

    assert notes.strip() == "## 0.74.0"


def test_slice_from_v0_74_0_to_v0_75_0_is_only_0_75_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.74.0", "v0.75.0")

    assert notes.strip() == "## 0.75.0"


def test_slice_from_v0_75_0_to_v0_76_0_is_only_0_76_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.75.0", "v0.76.0")

    assert notes.strip() == "## 0.76.0"


def test_slice_from_v0_76_0_to_v0_77_0_is_only_0_77_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.76.0", "v0.77.0")

    assert notes.strip() == "## 0.77.0"


def test_slice_from_v0_77_0_to_v0_78_0_is_only_0_78_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.77.0", "v0.78.0")

    assert notes.strip() == "## 0.78.0"


def test_slice_from_v0_78_0_to_v0_79_0_is_only_0_79_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.78.0", "v0.79.0")

    assert notes.strip() == "## 0.79.0"


def test_slice_from_v0_79_0_to_v0_80_0_is_only_0_80_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.79.0", "v0.80.0")

    assert notes.strip() == "## 0.80.0"


def test_slice_from_v0_80_0_to_v0_81_0_is_only_0_81_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.80.0", "v0.81.0")

    assert notes.strip() == "## 0.81.0"


def test_slice_from_v0_81_0_to_v0_82_0_is_only_0_82_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.81.0", "v0.82.0")

    assert notes.strip() == "## 0.82.0"


def test_slice_from_v0_82_0_to_v0_83_0_is_only_0_83_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.82.0", "v0.83.0")

    assert notes.strip() == "## 0.83.0"


def test_slice_from_v0_83_0_to_v0_84_0_is_only_0_84_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.83.0", "v0.84.0")

    assert notes.strip() == "## 0.84.0"


def test_slice_from_v0_84_0_to_v0_85_0_is_only_0_85_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.84.0", "v0.85.0")

    assert notes.strip() == "## 0.85.0"


def test_slice_from_v0_85_0_to_v0_86_0_is_only_0_86_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.85.0", "v0.86.0")

    assert notes.strip() == "## 0.86.0"


def test_slice_from_v0_86_0_to_v0_87_0_is_only_0_87_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.86.0", "v0.87.0")

    assert notes.strip() == "## 0.87.0"


def test_slice_from_v0_87_0_to_v0_88_0_is_only_0_88_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.87.0", "v0.88.0")

    assert notes.strip() == "## 0.88.0"


def test_slice_from_v0_88_0_to_v0_89_0_is_only_0_89_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.88.0", "v0.89.0")

    assert notes.strip() == "## 0.89.0"


def test_slice_from_v0_89_0_to_v0_90_0_is_only_0_90_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.89.0", "v0.90.0")

    assert notes.strip() == "## 0.90.0"


def test_slice_from_v0_90_0_to_v0_91_0_is_only_0_91_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.90.0", "v0.91.0")

    assert notes.strip() == "## 0.91.0"


def test_slice_from_v0_91_0_to_v0_92_0_is_only_0_92_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.91.0", "v0.92.0")

    assert notes.strip() == "## 0.92.0"


def test_slice_from_v0_92_0_to_v0_93_0_is_only_0_93_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.92.0", "v0.93.0")

    assert notes.strip() == "## 0.93.0"


def test_slice_from_v0_93_0_to_v0_94_0_is_only_0_94_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.93.0", "v0.94.0")

    assert notes.strip() == "## 0.94.0"


def test_slice_from_v0_94_0_to_v0_95_0_is_only_0_95_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.94.0", "v0.95.0")

    assert notes.strip() == "## 0.95.0"


def test_slice_from_v0_95_0_to_v0_96_0_is_only_0_96_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.95.0", "v0.96.0")

    assert notes.strip() == "## 0.96.0"


def test_slice_from_v0_96_0_to_v0_97_0_is_only_0_97_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.96.0", "v0.97.0")

    assert notes.strip() == "## 0.97.0"


def test_slice_from_v0_97_0_to_v0_98_0_is_only_0_98_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.97.0", "v0.98.0")

    assert notes.strip() == "## 0.98.0"


def test_slice_from_v0_98_0_to_v0_99_0_is_only_0_99_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.98.0", "v0.99.0")

    assert notes.strip() == "## 0.99.0"


def test_slice_from_v0_99_0_to_v0_100_0_is_only_0_100_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.99.0", "v0.100.0")

    assert notes.strip() == "## 0.100.0"


def test_slice_from_v0_100_0_to_v0_101_0_is_only_0_101_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.100.0", "v0.101.0")

    assert notes.strip() == "## 0.101.0"


def test_slice_from_v0_101_0_to_v0_102_0_is_only_0_102_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.101.0", "v0.102.0")

    assert notes.strip() == "## 0.102.0"


def test_slice_from_v0_102_0_to_v0_103_0_is_only_0_103_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.102.0", "v0.103.0")

    assert notes.strip() == "## 0.103.0"


def test_slice_from_v0_103_0_to_v0_104_0_is_only_0_104_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.103.0", "v0.104.0")

    assert notes.strip() == "## 0.104.0"


def test_slice_from_v0_104_0_to_v0_105_0_is_only_0_105_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.104.0", "v0.105.0")

    assert notes.strip() == "## 0.105.0"


def test_slice_from_v0_105_0_to_v0_106_0_is_only_0_106_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.105.0", "v0.106.0")

    assert notes.strip() == "## 0.106.0"


def test_slice_from_v0_106_0_to_v0_107_0_is_only_0_107_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.106.0", "v0.107.0")

    assert notes.strip() == "## 0.107.0"


def test_slice_from_v0_107_0_to_v0_108_0_is_only_0_108_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.107.0", "v0.108.0")

    assert notes.strip() == "## 0.108.0"


def test_slice_from_v0_108_0_to_v0_109_0_is_only_0_109_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.108.0", "v0.109.0")

    assert notes.strip() == "## 0.109.0"


def test_slice_from_v0_109_0_to_v0_110_0_is_only_0_110_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.109.0", "v0.110.0")

    assert notes.strip() == "## 0.110.0"


def test_slice_from_v0_110_0_to_v0_111_0_is_only_0_111_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.110.0", "v0.111.0")

    assert notes.strip() == "## 0.111.0"


def test_slice_from_v0_111_0_to_v0_112_0_is_only_0_112_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.111.0", "v0.112.0")

    assert notes.strip() == "## 0.112.0"


def test_slice_from_v0_112_0_to_v0_113_0_is_only_0_113_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.112.0", "v0.113.0")

    assert notes.strip() == "## 0.113.0"


def test_slice_from_v0_113_0_to_v0_114_0_is_only_0_114_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.113.0", "v0.114.0")

    assert notes.strip() == "## 0.114.0"


def test_slice_from_v0_114_0_to_v0_115_0_is_only_0_115_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.114.0", "v0.115.0")

    assert notes.strip() == "## 0.115.0"


def test_slice_from_v0_115_0_to_v0_116_0_is_only_0_116_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.115.0", "v0.116.0")

    assert notes.strip() == "## 0.116.0"


def test_slice_from_v0_116_0_to_v0_117_0_is_only_0_117_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.116.0", "v0.117.0")

    assert notes.strip() == "## 0.117.0"


def test_slice_from_v0_117_0_to_v0_118_0_is_only_0_118_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.117.0", "v0.118.0")

    assert notes.strip() == "## 0.118.0"


def test_slice_from_v0_118_0_to_v0_119_0_is_only_0_119_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.118.0", "v0.119.0")

    assert notes.strip() == "## 0.119.0"


def test_slice_from_v0_119_0_to_v0_120_0_is_only_0_120_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.119.0", "v0.120.0")

    assert notes.strip() == "## 0.120.0"


def test_slice_from_v0_120_0_to_v0_121_0_is_only_0_121_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.120.0", "v0.121.0")

    assert notes.strip() == "## 0.121.0"


def test_slice_from_v0_121_0_to_v0_122_0_is_only_0_122_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.121.0", "v0.122.0")

    assert notes.strip() == "## 0.122.0"


def test_slice_from_v0_122_0_to_v0_123_0_is_only_0_123_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.122.0", "v0.123.0")

    assert notes.strip() == "## 0.123.0"


def test_slice_from_v0_123_0_to_v0_124_0_is_only_0_124_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.123.0", "v0.124.0")

    assert notes.strip() == "## 0.124.0"


def test_slice_from_v0_124_0_to_v0_125_0_is_only_0_125_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.124.0", "v0.125.0")

    assert notes.strip() == "## 0.125.0"


def test_slice_from_v0_125_0_to_v0_126_0_is_only_0_126_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.125.0", "v0.126.0")

    assert notes.strip() == "## 0.126.0"


def test_slice_from_v0_126_0_to_v0_127_0_is_only_0_127_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.126.0", "v0.127.0")

    assert notes.strip() == "## 0.127.0"


def test_slice_from_v0_127_0_to_v0_128_0_is_only_0_128_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.127.0", "v0.128.0")

    assert notes.strip() == "## 0.128.0"


def test_slice_from_v0_128_0_to_v0_129_0_is_only_0_129_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.128.0", "v0.129.0")

    assert notes.strip() == "## 0.129.0"


def test_slice_from_v0_129_0_to_v0_130_0_is_only_0_130_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.129.0", "v0.130.0")

    assert notes.strip() == "## 0.130.0"


def test_slice_from_v0_130_0_to_v0_131_0_is_only_0_131_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.130.0", "v0.131.0")

    assert notes.strip() == "## 0.131.0"


def test_slice_from_v0_131_0_to_v0_132_0_is_only_0_132_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.131.0", "v0.132.0")

    assert notes.strip() == "## 0.132.0"


def test_slice_from_v0_132_0_to_v0_133_0_is_only_0_133_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.132.0", "v0.133.0")

    assert notes.strip() == "## 0.133.0"


def test_slice_from_v0_133_0_to_v0_134_0_is_only_0_134_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.133.0", "v0.134.0")

    assert notes.strip() == "## 0.134.0"


def test_slice_from_v0_134_0_to_v0_135_0_is_only_0_135_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.134.0", "v0.135.0")

    assert notes.strip() == "## 0.135.0"


def test_slice_from_v0_135_0_to_v0_136_0_is_only_0_136_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.135.0", "v0.136.0")

    assert notes.strip() == "## 0.136.0"


def test_slice_from_v0_136_0_to_v0_137_0_is_only_0_137_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.136.0", "v0.137.0")

    assert notes.strip() == "## 0.137.0"


def test_slice_from_v0_137_0_to_v0_138_0_is_only_0_138_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.137.0", "v0.138.0")

    assert notes.strip() == "## 0.138.0"


def test_slice_from_v0_138_0_to_v0_139_0_is_only_0_139_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.138.0", "v0.139.0")

    assert notes.strip() == "## 0.139.0"


def test_slice_from_v0_139_0_to_v0_140_0_is_only_0_140_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.139.0", "v0.140.0")

    assert notes.strip() == "## 0.140.0"


def test_slice_from_v0_140_0_to_v0_141_0_is_only_0_141_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.140.0", "v0.141.0")

    assert notes.strip() == "## 0.141.0"


def test_slice_from_v0_141_0_to_v0_142_0_is_only_0_142_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.141.0", "v0.142.0")

    assert notes.strip() == "## 0.142.0"


def test_slice_from_v0_142_0_to_v0_143_0_is_only_0_143_0() -> None:
    changelog = (REPO / "CHANGELOG.md").read_text()
    notes = _slice_sections(changelog, "v0.142.0", "v0.143.0")

    assert notes.strip() == "## 0.143.0"
