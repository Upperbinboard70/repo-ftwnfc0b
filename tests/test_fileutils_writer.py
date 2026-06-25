"""Comprehensive tests for fileutils.writer module."""

import csv
import json
import os

import pytest

from src.fileutils.writer import write_csv_from_dicts, write_json, write_lines


class TestWriteJson:
    def test_write_dict(self, tmp_path):
        filepath = str(tmp_path / "output.json")
        data = {"name": "test", "value": 42}
        write_json(filepath, data)
        with open(filepath) as f:
            result = json.load(f)
        assert result == data

    def test_write_list(self, tmp_path):
        filepath = str(tmp_path / "output.json")
        data = [1, 2, 3, "hello"]
        write_json(filepath, data)
        with open(filepath) as f:
            result = json.load(f)
        assert result == data

    def test_write_json_custom_indent(self, tmp_path):
        filepath = str(tmp_path / "output.json")
        data = {"a": 1}
        write_json(filepath, data, indent=4)
        with open(filepath) as f:
            content = f.read()
        assert "    " in content

    def test_write_json_creates_directory(self, tmp_path):
        filepath = str(tmp_path / "subdir" / "output.json")
        data = {"test": True}
        write_json(filepath, data)
        assert os.path.exists(filepath)

    def test_write_json_invalid_data(self, tmp_path):
        filepath = str(tmp_path / "output.json")
        with pytest.raises(TypeError):
            write_json(filepath, "not a dict or list")

    def test_write_json_unicode(self, tmp_path):
        filepath = str(tmp_path / "output.json")
        data = {"message": "Hello, world!"}
        write_json(filepath, data)
        with open(filepath, encoding="utf-8") as f:
            result = json.load(f)
        assert result == data


class TestWriteCsvFromDicts:
    def test_write_basic_csv(self, tmp_path):
        filepath = str(tmp_path / "output.csv")
        data = [
            {"name": "Alice", "age": "30"},
            {"name": "Bob", "age": "25"},
        ]
        write_csv_from_dicts(filepath, data)
        with open(filepath) as f:
            reader = csv.DictReader(f)
            rows = list(reader)
        assert len(rows) == 2
        assert rows[0]["name"] == "Alice"

    def test_write_csv_with_fieldnames(self, tmp_path):
        filepath = str(tmp_path / "output.csv")
        data = [{"name": "Alice", "city": "NYC"}]
        write_csv_from_dicts(filepath, data, fieldnames=["name", "city"])
        with open(filepath) as f:
            reader = csv.DictReader(f)
            rows = list(reader)
        assert "city" in rows[0]
        assert rows[0]["name"] == "Alice"

    def test_write_csv_creates_directory(self, tmp_path):
        filepath = str(tmp_path / "subdir" / "output.csv")
        data = [{"col": "val"}]
        write_csv_from_dicts(filepath, data)
        assert os.path.exists(filepath)

    def test_write_csv_invalid_data_type(self, tmp_path):
        filepath = str(tmp_path / "output.csv")
        with pytest.raises(TypeError):
            write_csv_from_dicts(filepath, "not a list")

    def test_write_csv_empty_data(self, tmp_path):
        filepath = str(tmp_path / "output.csv")
        with pytest.raises(ValueError):
            write_csv_from_dicts(filepath, [])


class TestWriteLines:
    def test_write_lines_with_newline(self, tmp_path):
        filepath = str(tmp_path / "output.txt")
        lines = ["line1", "line2", "line3"]
        write_lines(filepath, lines)
        with open(filepath) as f:
            content = f.read()
        assert content == "line1\nline2\nline3\n"

    def test_write_lines_without_newline(self, tmp_path):
        filepath = str(tmp_path / "output.txt")
        lines = ["a", "b", "c"]
        write_lines(filepath, lines, newline=False)
        with open(filepath) as f:
            content = f.read()
        assert content == "abc"

    def test_write_lines_empty_list(self, tmp_path):
        filepath = str(tmp_path / "output.txt")
        write_lines(filepath, [])
        with open(filepath) as f:
            content = f.read()
        assert content == ""

    def test_write_lines_creates_directory(self, tmp_path):
        filepath = str(tmp_path / "subdir" / "output.txt")
        write_lines(filepath, ["test"])
        assert os.path.exists(filepath)

    def test_write_lines_invalid_data(self, tmp_path):
        filepath = str(tmp_path / "output.txt")
        with pytest.raises(TypeError):
            write_lines(filepath, "not a list")

    def test_write_lines_non_string_items(self, tmp_path):
        filepath = str(tmp_path / "output.txt")
        lines = [1, 2, 3]
        write_lines(filepath, lines)
        with open(filepath) as f:
            content = f.read()
        assert content == "1\n2\n3\n"
