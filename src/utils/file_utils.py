from pathlib import Path


def detect_separator(file_path: str) -> str:
    """
    Detect separator according to file name.
    Supports:
    - .csv
    - .tsv
    - .tsv__
    """

    suffix = Path(file_path).suffix.lower()

    if suffix == ".csv":
        return ","

    if suffix == ".tsv" or suffix == ".tsv__":
        return "\t"

    raise ValueError(
        f"Unsupported file type: {suffix}. Expected .csv or .tsv"
    )


def ensure_directory(path: str) -> None:
    """
    Create directory if it does not exist.
    """

    Path(path).mkdir(
        parents=True,
        exist_ok=True,
    )