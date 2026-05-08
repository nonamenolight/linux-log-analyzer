import logging

from linux_log_analyzer.pipeline import do_scan, do_stats

def test_do_scan(tmp_path, caplog):
    """
    Test scan pipeline.
    """

    log_file = tmp_path / "app.log"
    log_file.write_text("error")

    caplog.set_level(logging.INFO)
    do_scan(
        path=str(tmp_path),
        suffixes=["log"]
    )

    assert "Found 1 files" in caplog.text

def test_do_stats(tmp_path, caplog):
    """
    Test statistics pipeline.
    """

    caplog.set_level(logging.INFO)

    log_file = tmp_path / "app.log"

    log_file.write_text(
        """
        INFO Service started
        ERROR Database failed
        WARNING CPU high
        INFO Request received
        """
    )

    result = do_stats(
        path=str(tmp_path),
        suffixes=["log"]
    )

    assert result["INFO"] == 2
    assert result["ERROR"] == 1
    assert result["WARNING"] == 1

    assert "Analyzed 1 files" in caplog.text