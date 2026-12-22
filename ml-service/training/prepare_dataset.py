from pathlib import Path


RAW_DIR = Path("datasets/raw")
PROCESSED_DIR = Path("datasets/processed")


def prepare() -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


if __name__ == "__main__":
    prepare()
