"""Comprehensive tests for fileutils.reader module."""

import json
import os
import tempfile

import pytest

from src.fileutils.reader import count_lines, read_csv_to_dicts, read_json, read_lines


class TestReadJson:
    def test_read_valid_json_dict(self, tmp_path):
        filepath = tmp_path / "data.json"
        data = {"name": "test", "value": 42}
        filepath.write_text(json.dumps(data))
        result = read_json(str(filepath))
        assert result == data

    def test_read_valid_json_list(self, tmp_path):
        filepath = tmp_path / "data.json"
        data = [1, 2, 3, "hello"]
        filepath.write_text(json.dumps(data))
        result = read_json(str(filepath))
        assert result == data

    def test_read_nested_json(self, tmp_path):
        filepath = tmp_path / "data.json"
        data = {"users": [{"name": "Alice", "age": 30}, {"name": "Bob", "age": 25}]}
        filepath.write_text(json.dumps(data))
        result = read_json(str(filepath))
        assert result == data

    def test_read_json_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            read_json("/nonexistent/path/file.json")

    def test_read_json_invalid_json(self, tmp_path):
        filepath = tmp_path / "bad.json"
        filepath.write_text("not valid json {{{")
        with pytest.raises(json.JSONDecodeError):
            read_json(str(filepath))


class TestReadCsvToDicts:
    def test_read_basic_csv(self, tmp_path):
        filepath = tmp_path / "data.csv"
        filepath.write_text("name,age,city\nAlice,30,NYC\nBob,25,LA\n")
        result = read_csv_to_dicts(str(filepath))
        assert len(result) == 2
        assert result[0] == {"name": "Alice", "age": "30", "city": "NYC"}
        assert result[1] == {"name": "Bob", "age": "25", "city": "LA"}

    def test_read_csv_single_column(self, tmp_path):
        filepath = tmp_path / "data.csv"
        filepath.write_text("item\napple\nbanana\n")
        result = read_csv_to_dicts(str(filepath))
        assert len(result) == 2
        assert result[0] == {"item": "apple"}

    def test_read_csv_empty_file_with_header(self, tmp_path):
        filepath = tmp_path / "data.csv"
        filepath.write_text("name,age\n")
        result = read_csv_to_dicts(str(filepath))
        assert result == []

    def test_read_csv_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            read_csv_to_dicts("/nonexistent/path/file.csv")


class TestReadLines:
    def test_read_lines_stripped(self, tmp_path):
        filepath = tmp_path / "lines.txt"
        filepath.write_text("line1\nline2\nline3\n")
        result = read_lines(str(filepath), strip=True)
        assert result == ["line1", "line2", "line3"]

    def test_read_lines_not_stripped(self, tmp_path):
        filepath = tmp_path / "lines.txt"
        filepath.write_text("line1\nline2\n")
        result = read_lines(str(filepath), strip=False)
        assert result == ["line1\n", "line2\n"]

    def test_read_lines_empty_file(self, tmp_path):
        filepath = tmp_path / "empty.txt"
        filepath.write_text("")
        result = read_lines(str(filepath))
        assert result == []

    def test_read_lines_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            read_lines("/nonexistent/path/file.txt")


class TestCountLines:
    def test_count_lines_multiple(self, tmp_path):
        filepath = tmp_path / "lines.txt"
        filepath.write_text("line1\nline2\nline3\n")
        assert count_lines(str(filepath)) == 3

    def test_count_lines_single(self, tmp_path):
        filepath = tmp_path / "lines.txt"
        filepath.write_text("only one line\n")
        assert count_lines(str(filepath)) == 1

    def test_count_lines_empty(self, tmp_path):
        filepath = tmp_path / "empty.txt"
        filepath.write_text("")
        assert count_lines(str(filepath)) == 0

    def test_count_lines_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            count_lines("/nonexistent/path/file.txt")
