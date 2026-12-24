#!/usr/bin/env python3
"""Build the PII classifier's training file from the data-point file(s).

The source files keep one row per data point:

    original_column_name, variation, data_type, schema_text,
    pii_category, pii_status, sensitivity_level, confidentiality_level

where `variation` lists every name the column goes by, comma-separated, and
`schema_text` is its description. A real database column has exactly one name,
so the training file gets one row per name instead:

  1. each name with the data point's description, and
  2. each name again with an empty description, since most real columns have
     none. A name that cannot decide the label on its own gets the label
     "Unresolved" in this copy: a name of 1-2 characters, or a name that
     appears under data points with different categories.

Exact duplicate rows are dropped. Standard library only.

Usage:
    python scripts/build_pii_training_set.py \\
        resources/pii_training_dataset_restructured_updated.csv \\
        resources/pii_negative_cases_draft.csv \\
        -o resources/pii_training_set.csv
"""
import argparse
import collections
import csv
import sys

SOURCE_COLUMNS = ['original_column_name', 'variation', 'data_type', 'schema_text',
                  'pii_category', 'pii_status', 'sensitivity_level', 'confidentiality_level']
OUTPUT_COLUMNS = ['original_column_name', 'column_name', 'data_type', 'schema_text',
                  'has_description', 'pii_category', 'pii_status',
                  'sensitivity_level', 'confidentiality_level']
UNRESOLVED = 'Unresolved'
SHORT_NAME_MAX = 2   # names this short carry no meaning on their own


def read_data_points(paths):
    rows = []
    for path in paths:
        with open(path, encoding='utf-8-sig', newline='') as f:
            reader = csv.DictReader(f)
            missing = [c for c in SOURCE_COLUMNS if c not in (reader.fieldnames or [])]
            if missing:
                sys.exit(f'{path}: missing column(s) {missing}')
            for line_no, row in enumerate(reader, start=2):
                row = {k: (v or '').strip() for k, v in row.items() if k in SOURCE_COLUMNS}
                if not row['original_column_name']:
                    print(f'warning: {path}:{line_no} has no original_column_name; skipped', file=sys.stderr)
                    continue
                row['_source'] = f'{path}:{line_no}'
                rows.append(row)
    return rows


def names_of(row):
    """The data point's names: its variations, plus the original name itself."""
    names = [n.strip() for n in row['variation'].split(',') if n.strip()]
    if row['original_column_name'] not in names:
        names.insert(0, row['original_column_name'])
    return list(dict.fromkeys(names))   # drop repeats, keep order


def build(rows):
    # Categories each name appears under, across all data points
    categories_by_name = collections.defaultdict(set)
    for row in rows:
        for name in names_of(row):
            categories_by_name[name].add(row['pii_category'])

    def unresolved_without_description(name):
        return len(name) <= SHORT_NAME_MAX or len(categories_by_name[name]) > 1

    out, seen = [], set()

    def add(row, name, description, label_row):
        key = (name, row['data_type'], description, label_row['pii_category'])
        if key in seen:
            return
        seen.add(key)
        out.append({
            'original_column_name': row['original_column_name'],
            'column_name': name,
            'data_type': row['data_type'],
            'schema_text': description,
            'has_description': 'yes' if description else 'no',
            'pii_category': label_row['pii_category'],
            'pii_status': label_row['pii_status'],
            'sensitivity_level': label_row['sensitivity_level'],
            'confidentiality_level': label_row['confidentiality_level'],
        })

    unresolved = {'pii_category': UNRESOLVED, 'pii_status': UNRESOLVED,
                  'sensitivity_level': UNRESOLVED, 'confidentiality_level': UNRESOLVED}
    for row in rows:
        for name in names_of(row):
            if row['schema_text']:
                add(row, name, row['schema_text'], row)
            add(row, name, '', unresolved if unresolved_without_description(name) else row)
    return out, categories_by_name


def check_conflicts(out):
    """The same name, type and description must not carry two labels."""
    labels = collections.defaultdict(set)
    for r in out:
        labels[(r['column_name'], r['data_type'], r['schema_text'])].add(r['pii_category'])
    return {k: v for k, v in labels.items() if len(v) > 1}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('sources', nargs='+', help='data-point CSV file(s), in the format above')
    ap.add_argument('-o', '--output', required=True, help='training CSV to write')
    args = ap.parse_args()

    rows = read_data_points(args.sources)
    out, categories_by_name = build(rows)

    with open(args.output, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS)
        w.writeheader()
        w.writerows(out)

    with_desc = sum(r['has_description'] == 'yes' for r in out)
    unres = sum(r['pii_category'] == UNRESOLVED for r in out)
    shared = sum(1 for c in categories_by_name.values() if len(c) > 1)
    print(f'data points read:        {len(rows)}')
    print(f'training rows written:   {len(out)}  ->  {args.output}')
    print(f'  with a description:    {with_desc}')
    print(f'  without a description: {len(out) - with_desc}  (of which Unresolved: {unres})')
    print(f'names used by data points with different categories: {shared}')
    print('rows per category:')
    for cat, n in collections.Counter(r['pii_category'] for r in out).most_common():
        print(f'  {n:6}  {cat}')

    conflicts = check_conflicts(out)
    if conflicts:
        print(f'\nwarning: {len(conflicts)} name + type + description combinations have more than one '
              'label; fix them in the source file:', file=sys.stderr)
        for (name, dtype, desc), cats in list(conflicts.items())[:20]:
            print(f'  {name} ({dtype}) "{desc[:50]}" -> {sorted(cats)}', file=sys.stderr)


if __name__ == '__main__':
    main()
