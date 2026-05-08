import os
import pytest

from linux_log_analyzer.file_scan import scan_files


def test_scan_files_basic(tmp_path):
    """
    Test basic file scanning.
    """

    # 创建测试文件
    log_file = tmp_path / "app.log"
    txt_file = tmp_path / "readme.txt"
    py_file = tmp_path / "main.py"

    log_file.write_text("error log")
    txt_file.write_text("hello")
    py_file.write_text("print('test')")

    result = scan_files(
        path=str(tmp_path),
        suffixes=["log", "txt"],
        recursive=False
    )

    assert len(result) == 2

    filenames = [os.path.basename(f) for f in result]

    assert "app.log" in filenames
    assert "readme.txt" in filenames

def test_scan_files_recursive(tmp_path):
    """
    Test recursive file scanning.
    """

    # 创建子目录
    logs_dir = tmp_path / "logs"
    app_dir = logs_dir / "app"

    logs_dir.mkdir()
    app_dir.mkdir()

    # 创建测试文件
    log_file = app_dir / "server.log"
    txt_file = app_dir / "note.txt"

    log_file.write_text("server error")
    txt_file.write_text("hello")

    result = scan_files(
        path=str(tmp_path),
        suffixes=["log"],
        recursive=True
    )

    assert len(result) == 1

    filenames = [os.path.basename(f) for f in result]

    assert "server.log" in filenames

def test_scan_files_invalid_path():
    """
    Test invalid path handling.
    """

    with pytest.raises(ValueError):
        scan_files(
            path="/this/path/does/not/exist",
            suffixes=["log"]
        )