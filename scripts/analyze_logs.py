import argparse
import logging

from linux_log_analyzer.pipeline import do_scan, do_stats


logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)


def main():
    parser = argparse.ArgumentParser(
        description="Linux Log Analyzer"
    )

    subparsers = parser.add_subparsers(
        dest="command"
    )

    # scan command
    scan_parser = subparsers.add_parser(
        "scan",
        help="Scan log files"
    )

    scan_parser.add_argument(
        "--path",
        required=True,
        help="Target directory path"
    )

    scan_parser.add_argument(
        "--suffix",
        nargs="+",
        required=True,
        help="File suffix filters"
    )

    scan_parser.add_argument(
        "--recursive",
        action="store_true",
        help="Scan recursively"
    )

    scan_parser.add_argument(
        "--json",
        action="store_true",
        help="Output JSON format"
    )

    # stats command
    stats_parser = subparsers.add_parser(
        "stats",
        help="Analyze log statistics"
    )

    stats_parser.add_argument(
        "--path",
        required=True,
        help="Target directory path"
    )

    stats_parser.add_argument(
        "--suffix",
        nargs="+",
        required=True,
        help="File suffix filters"
    )

    stats_parser.add_argument(
        "--recursive",
        action="store_true",
        help="Scan recursively"
    )

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return

    if args.command == "scan":
        do_scan(
            path=args.path,
            suffixes=args.suffix,
            recursive=args.recursive,
            json_mode=args.json
        )

    elif args.command == "stats":
        do_stats(
            path=args.path,
            suffixes=args.suffix,
            recursive=args.recursive
        )


if __name__ == "__main__":
    main()