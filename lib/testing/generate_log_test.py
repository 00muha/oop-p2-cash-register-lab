from datetime import datetime

import pytest

from generate_log import generate_log


def test_generate_log_writes_entries_with_date_filename(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    entries = ["Entry one", "Entry two"]

    filename = generate_log(entries)

    assert filename == f"log_{datetime.now().strftime('%Y%m%d')}.txt"
    assert (tmp_path / filename).read_text(encoding="utf-8").splitlines() == entries


def test_generate_log_creates_empty_file_for_empty_list(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    filename = generate_log([])

    assert (tmp_path / filename).read_text(encoding="utf-8") == ""


@pytest.mark.parametrize("invalid_entries", ["not a list", None, ("entry",)])
def test_generate_log_rejects_non_list_input(invalid_entries):
    with pytest.raises(ValueError):
        generate_log(invalid_entries)