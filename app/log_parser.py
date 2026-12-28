
import re
import json
import sys
from pathlib import Path

# MSVC formats:
# File.c(120): warning C4013: message
# File.c(120,5): error C2065: message
# File.c:120:5: error: message

PATTERNS = [
    re.compile(
        r"^(?P<file>.+?)\((?P<line>\d+)"
        r"(?:,(?P<column>\d+))?\):\s*"
        r"(?P<severity>fatal error|error|warning)\s+"
        r"(?P<code>C\d{4,5}):\s*(?P<message>.*)$",
        re.I
    ),
    re.compile(
        r"^(?P<file>.+?):(?P<line>\d+):"
        r"(?P<column>\d+):\s*"
        r"(?P<severity>error|warning):\s*"
        r"(?P<message>.*)$",
        re.I
    )
]

def parse_log(log_path):
    results = []

    with open(log_path, "r", encoding="utf-8",
              errors="replace") as f:

        for line in f:
            line = line.strip()

            for pattern in PATTERNS:
                match = pattern.match(line)

                if not match:
                    continue

                item = match.groupdict()

                item["diagnostic_type"] = (
                    item.pop("severity").lower()
                )

                item["line"] = int(item["line"])
                item["column"] = (
                    int(item["column"])
                    if item.get("column") else None
                )

                item["tool"] = "cl.exe"
                item["original_message"] = line

                results.append(item)
                break

    return results


def main():
    if len(sys.argv) < 2:
        print("Usage: python log_parser.py build.log")
        sys.exit(1)

    log_path = Path(sys.argv[1])
    if not log_path.is_file():
        print(f"Error: input log file not found: {log_path}")
        sys.exit(1)

    records = parse_log(log_path)
    output = json.dumps(records, indent=2, ensure_ascii=False)

    # Write the parsed results to .\logs\result.log under the current working directory.
    output_dir = Path.cwd() / "logs"
    output_dir.mkdir(parents=True, exist_ok=True)
    result_path = output_dir / "result.log"
    result_path.write_text(output + "\n", encoding="utf-8")

    # Keep the original console output behavior.
    print(output)
    print(f"\nParsed {len(records)} diagnostic(s). Results saved to: {result_path.resolve()}")


if __name__ == "__main__":
    main()
