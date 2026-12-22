"""Compare CSV exports by a unique key, ignoring row and column order."""
import argparse
import csv
import json
import sys


def read(path, key):
    with open(path, encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        header = next(rows, [])
        if key not in header or len(set(header)) != len(header) or not all(header):
            raise ValueError(f"{path}: headers must be unique, nonempty and include {key!r}")
        result = {}
        for values in rows:
            if not values:
                continue
            if len(values) != len(header):
                raise ValueError(f"{path}:{rows.line_num}: wrong field count")
            row = dict(zip(header, values))
            identity = row.pop(key)
            if not identity.strip() or identity in result:
                raise ValueError(f"{path}:{rows.line_num}: empty or duplicate key")
            result[identity] = row
        return set(header), result


def diff(before, after):
    result = {"added": sorted(after.keys() - before.keys()),
              "removed": sorted(before.keys() - after.keys()), "changed": {}}
    for key in sorted(before.keys() & after.keys()):
        fields = [name for name in sorted(before[key]) if before[key][name] != after[key][name]]
        if fields:
            result["changed"][key] = fields
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before")
    parser.add_argument("after")
    parser.add_argument("--key", required=True)
    args = parser.parse_args()
    try:
        left, before = read(args.before, args.key)
        right, after = read(args.after, args.key)
        if left != right:
            raise ValueError("column names differ")
    except (csv.Error, OSError, ValueError) as error:
        parser.error(str(error))
    result = diff(before, after)
    print(json.dumps(result, indent=2))
    return int(any(result.values()))


if __name__ == "__main__":
    sys.exit(main())
