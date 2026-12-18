
from filewatch import (
    hash_file,
    build_snapshot,
    save_baseline,
    load_baseline,
    check_changes
)


def test_hash_file(tmp_path):
    file = tmp_path / "test.txt"
    file.write_text("Hello")

    assert hash_file(file) == hash_file(file)


def test_build_snapshot(tmp_path):
    file = tmp_path / "test.txt"
    file.write_text("Hello")

    snapshot = build_snapshot(tmp_path)

    assert "test.txt" in snapshot


def test_nested_folder(tmp_path):
    folder = tmp_path / "subfolder"
    folder.mkdir()

    (folder / "nested.txt").write_text("Nested")

    snapshot = build_snapshot(tmp_path)

    assert "subfolder/nested.txt" in snapshot


def test_save_and_load_baseline(tmp_path):
    file = tmp_path / "test.txt"
    file.write_text("Hello")

    baseline = tmp_path / "baseline.json"
    snapshot = build_snapshot(tmp_path)

    save_baseline(snapshot, baseline)
    loaded = load_baseline(baseline)

    assert loaded == snapshot


def test_detect_added_modified_deleted(tmp_path, capsys):
    file1 = tmp_path / "file1.txt"
    file1.write_text("Original")

    file2 = tmp_path / "file2.txt"
    file2.write_text("To be deleted")

    baseline = tmp_path / "baseline.json"

    save_baseline(build_snapshot(tmp_path), baseline)

    file1.write_text("Modified")
    file2.unlink()

    (tmp_path / "newfile.txt").write_text("New file")

    check_changes(tmp_path, baseline)

    output = capsys.readouterr().out

    assert "newfile.txt" in output
    assert "file1.txt" in output
    assert "file2.txt" in output
