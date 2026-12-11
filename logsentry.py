#!/usr/bin/env python3
"""
LogSentry - beginner authentication log analyzer.

Reads generated sample authentication logs, extracts fields with named
regular-expression groups, and reports successful, failed, and malformed lines.
"""

import re
import sys
from pathlib import Path

# Expected format:
# 2026-12-09 09:15:22 username=rahul ip=192.168.1.10 status=SUCCESS
LOG_PATTERN = re.compile(
    r"^(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"username=(?P<username>[A-Za-z0-9_.-]+) "
    r"ip=(?P<ip>(?:\d{1,3}\.){3}\d{1,3}) "
    r"status=(?P<status>SUCCESS|FAILED)$"
)


def parse_log_file(file_path):
    """Read and parse a log file; return parsed records and line counts."""
    records = []
    total_lines = 0
    malformed_lines = 0

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            for line_number, raw_line in enumerate(f, start=1):
                total_lines += 1
                line = raw_line.strip()

                # Show each original line as requested.
                print(f"[LINE {line_number:02}] {line}")

                match = LOG_PATTERN.fullmatch(line)
                if not match:
                    malformed_lines += 1
                    print("           -> SKIPPED: line does not match the expected format")
                    continue

                record = match.groupdict()
                records.append(record)
                print(
                    "           -> PARSED: "
                    f"time={record['timestamp']} | "
                    f"user={record['username']} | "
                    f"ip={record['ip']} | "
                    f"result={record['status']}"
                )

    except FileNotFoundError:
        print(f"\nError: Could not find '{file_path}'.", file=sys.stderr)
        print("Keep sample_auth.log in the same folder as logsentry.py.", file=sys.stderr)
        sys.exit(1)
    except OSError as error:
        print(f"\nError reading file: {error}", file=sys.stderr)
        sys.exit(1)

    return records, total_lines, malformed_lines


def print_summary(records, total_lines, malformed_lines):
    """Print totals calculated from successfully parsed records."""
    successful = sum(1 for item in records if item["status"] == "SUCCESS")
    failed = sum(1 for item in records if item["status"] == "FAILED")

    print("\n" + "=" * 42)
    print("             LOGSENTRY REPORT")
    print("=" * 42)
    print(f"Total lines       : {total_lines}")
    print(f"Valid records     : {len(records)}")
    print(f"Successful logins : {successful}")
    print(f"Failed logins     : {failed}")
    print(f"Malformed lines   : {malformed_lines}")
    print("=" * 42)


def main():
    # Optional filename: python logsentry.py another_file.log
    log_file = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("sample_auth.log")
    records, total_lines, malformed_lines = parse_log_file(log_file)
    print_summary(records, total_lines, malformed_lines)


if __name__ == "__main__":
    main()
