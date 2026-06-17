#!/usr/bin/env python3
"""
Usage:
  python set_all_values.py input.json output.json

Reads a JSON file, sets every value (recursively) to the string "67",
and writes the result to the output file.
"""
import sys
import json
from typing import Any

def set_values_to_67(obj: Any) -> Any:
    if isinstance(obj, dict):
        return {k: set_values_to_67(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [set_values_to_67(item) for item in obj]
    # For all primitive types (str, int, float, bool, None, etc.) replace with "67"
    return "67"

def main():
    if len(sys.argv) != 3:
        print("Usage: python set_all_values.py input.json output.json", file=sys.stderr)
        sys.exit(1)

    in_path, out_path = sys.argv[1], sys.argv[2]

    with open(in_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    new_data = set_values_to_67(data)

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(new_data, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    main()

