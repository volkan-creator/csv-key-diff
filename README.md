# CSV Key Diff

Compare two inventory exports by ID even if the spreadsheet was sorted or
the columns moved. The JSON report lists added and removed IDs and which
fields changed. It omits non-key cell values. IDs may still be sensitive.

Download the source and run from this directory with Python 3.10+.

    python csv_key_diff.py examples/before.csv examples/after.csv --key id

Expect 03 added, 02 removed and stock changed for 01. Exit 1 signals differences,
0 means identical records and 2 indicates invalid input. Use UTF-8 comma-separated
files with matching unique headers. Keys must be unique and nonblank.
Values are exact strings, so 01 differs from 1. Both files must fit in memory.
Blank lines are skipped.

## Contributing

Browse [open tasks](https://github.com/volkan-creator/csv-key-diff/issues).
Comment before starting. Include a tiny synthetic fixture and a regression test.
Run python -m unittest -v from this directory. No dependencies required.
