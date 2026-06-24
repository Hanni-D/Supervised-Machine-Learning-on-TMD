
import pandas as pd
from src.clinical.select_sample_columns import extract_instance_number, get_columns_for_sample, select_sample_columns


def test_extract_instance_number():
    assert extract_instance_number("TEXT0.0") == 0
    assert extract_instance_number("TEXT1.0") == 1
    assert extract_instance_number("TEXT123.4") == 3
    assert extract_instance_number("TEXT12.4") == 2


def test_extract_instance_number_without_suffix():
    assert extract_instance_number("eid") is None
    assert extract_instance_number("HAB_DurationOfWalks") is None


def test_get_columns_for_sample_zero():
    columns = [
        "eid",
        "HAB_DurationOfWalks0.0",
        "HAB_DurationOfWalks1.0",
        "HAB_DurationOfWalks2.0",
        "HAB_DurationOfWalks3.0",
        "HAB_Other0.1",
    ]

    result = get_columns_for_sample(columns, sample_number=0)

    assert result == [
        "eid",
        "HAB_DurationOfWalks0.0",
        "HAB_Other0.1",
    ]


def test_select_sample_columns_creates_expected_tsv(tmp_path):
    input_path = tmp_path / "input.tsv"
    output_base_path = tmp_path / "output_sample0"

    df = pd.DataFrame({
        "eid": ["1", "2"],
        "HAB_A0.0": ["10", "20"],
        "HAB_A1.0": ["30", "40"],
        "HAB_B0.1": ["yes", "no"],
        "HAB_B2.0": ["5", "6"],
    })

    df.to_csv(
        input_path,
        sep="\t",
        index=False,
        encoding="ascii",
    )

    select_sample_columns(
        input_path=str(input_path),
        output_base_path=str(output_base_path),
        sample_number=0,
    )

    output_path = tmp_path / "output_sample0.tsv"

    result = pd.read_csv(
        output_path,
        sep="\t",
        encoding="ascii",
        dtype=str,
        na_filter=False,
    )

    assert list(result.columns) == [
        "eid",
        "HAB_A0.0",
        "HAB_B0.1",
    ]

    assert result.shape == (2, 3)
