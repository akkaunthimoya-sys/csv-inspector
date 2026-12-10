#!/usr/bin/env python3
"""Summarize CSV columns and missing values without changing the source."""
import argparse
import csv
from collections import Counter
from pathlib import Path


def inspect(path, encoding='utf-8-sig'):
    with path.open(newline='', encoding=encoding) as stream:
        reader = csv.reader(stream)
        header = next(reader, None)
        if header is None:
            raise ValueError('CSV is empty')
        missing = [0] * len(header)
        rows = 0
        inconsistent = 0
        for row in reader:
            rows += 1
            if len(row) != len(header):
                inconsistent += 1
            for i in range(len(header)):
                if i >= len(row) or not row[i].strip():
                    missing[i] += 1
        return header, rows, missing, inconsistent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv_file', type=Path)
    parser.add_argument('--encoding', default='utf-8-sig')
    args = parser.parse_args()
    try:
        header, rows, missing, inconsistent = inspect(args.csv_file, args.encoding)
    except (OSError, UnicodeError, ValueError, csv.Error) as exc:
        parser.exit(1, f'Error: {exc}\n')
    print(f'Rows: {rows}; columns: {len(header)}; irregular rows: {inconsistent}')
    for i, name in enumerate(header):
        print(f'{i + 1}. {name or "(unnamed)"}: {missing[i]} missing')


if __name__ == '__main__':
    main()
