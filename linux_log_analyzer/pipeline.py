import json
import logging

from linux_log_analyzer.file_scan import scan_files
from linux_log_analyzer.log_analyzer import analyze_log_file

logger = logging.getLogger(__name__)


def do_scan(path, suffixes, recursive=False, json_mode=False):
    """
    Execute file scanning pipeline.
    """

    result = scan_files(
        path=path,
        suffixes=suffixes,
        recursive=recursive
    )

    if json_mode:
        logger.info(json.dumps(result, indent=2))
        return

    logger.info(f"Found {len(result)} files")

    for file_path in result:
        logger.info(file_path)

def do_stats(path, suffixes, recursive=False):
    """
    Execute log statistics pipeline.
    """

    files = scan_files(
        path=path,
        suffixes=suffixes,
        recursive=recursive
    )

    summary = {
        "ERROR": 0,
        "WARNING": 0,
        "INFO": 0
    }

    for file_path in files:
        result = analyze_log_file(file_path)

        summary["ERROR"] += result["ERROR"]
        summary["WARNING"] += result["WARNING"]
        summary["INFO"] += result["INFO"]

    logger.info(f"Analyzed {len(files)} files")

    logger.info(
        f"ERROR={summary['ERROR']} "
        f"WARNING={summary['WARNING']} "
        f"INFO={summary['INFO']}"
    )

    return summary