"""Tests for file categorization and safe move planning."""

from main import category, organize, plan_moves


def test_category_uses_lowercase_suffix():
    """Suffixless files receive a dedicated folder."""
    from pathlib import Path

    assert category(Path("PHOTO.JPG")) == "jpg"
    assert category(Path("README")) == "no-extension"


def test_plan_moves_and_dry_run_leave_files_untouched(tmp_path):
    """Planning returns categorized paths without moving source files."""
    from pathlib import Path

    source = tmp_path / "notes.TXT"
    source.write_text("hello", encoding="utf-8")

    plans = plan_moves(tmp_path)
    organize(tmp_path)

    assert plans == [(source, tmp_path / "txt" / "notes.TXT")]
    assert source.exists()
