#!/usr/bin/env python3

import argparse
import re
from pathlib import Path

import pandas as pd

from src.utils.file_utils import detect_separator


def extract_instance_number(column_name: str):
    """
    Extract X from suffix X.Y

    Examples:
        ABC3.0      -> 3
        ABC123.0    -> 3
        TEXT12.4    -> 2
    """

    match = re.search(r"(\d)\.\d+$", column_name)

    if match is None:
        return None

    return int(match.group(1))


def get_columns_for_sample(
    columns,
    sample_number: int,
    eid_column: str = "eid",
):
    columns_to_keep = []

    for col in columns:

        if col == eid_column:
            continue

        digit = extract_instance_number(col)

        if digit == sample_number:
            columns_to_keep.append(col)

    return [eid_column] + columns_to_keep


def select_sample_columns(
    input_path: str,
    output_base_path: str,
    sample_number: int,
):
    sep = detect_separator(input_path)

    header_df = pd.read_csv(
        input_path,
        sep=sep,
        encoding="ascii",
        nrows=0,
    )

    columns = list(header_df.columns)

    if "eid" not in [c.lower() for c in columns]:
        raise ValueError(
            "Column 'eid' was not found in the input file"
        )

    selected_columns = get_columns_for_sample(
        columns=columns,
        sample_number=sample_number,
    )

    total_columns = len(columns)

    print(
        f"Selected {len(selected_columns) - 1} columns "
        f"out of {total_columns} columns"
        f"for sample {sample_number}"
    )

    df = pd.read_csv(
        input_path,
        sep=sep,
        encoding="ascii",
        usecols=selected_columns,
        dtype=str,
        na_filter=False,
    )

    output_base = Path(output_base_path)

    output_base.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    tsv_path = output_base.with_suffix(".tsv")

    df.to_csv(
        tsv_path,
        sep="\t",
        index=False,
        encoding="ascii",
    )

    print(f"Saved TSV: {tsv_path}")

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--input",
        required=True,
    )

    parser.add_argument(
        "--output",
        required=True,
    )

    parser.add_argument(
        "--sample",
        required=True,
        type=int,
        choices=[0, 1, 2, 3],
    )

    args = parser.parse_args()

    select_sample_columns(
        input_path=args.input,
        output_base_path=args.output,
        sample_number=args.sample,
    )


if __name__ == "__main__":
    main()