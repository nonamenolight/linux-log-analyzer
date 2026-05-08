def analyze_log_file(file_path):
    """
    Analyze log levels in a log file.

    Args:
        file_path (str): Target log file path.

    Returns:
        dict: Log statistics.
    """

    stats = {
        "ERROR": 0,
        "WARNING": 0,
        "INFO": 0
    }

    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            upper_line = line.upper()

            if "ERROR" in upper_line:
                stats["ERROR"] += 1

            if "WARNING" in upper_line:
                stats["WARNING"] += 1

            if "INFO" in upper_line:
                stats["INFO"] += 1

    return stats