import os
import pytest


@pytest.fixture
def temp_file(tmp_path):
    path = tmp_path / "test_data.txt"
    path.write_text("test content")   # setup
    yield path
    os.remove(path)                   # teardown

def test_file_content(temp_file):
    assert temp_file.read_text() == "test content"
