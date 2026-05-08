from linux_log_analyzer.log_analyzer import analyze_log_file


def test_analyze_log_file(tmp_path):
    """
    Test log analysis.
    """

    log_file = tmp_path / "app.log"

    log_file.write_text(
        """
        INFO Application started
        ERROR Database connection failed
        WARNING Memory usage high
        INFO Request received
        """
    )

    result = analyze_log_file(str(log_file))

    assert result["INFO"] == 2
    assert result["ERROR"] == 1
    assert result["WARNING"] == 1