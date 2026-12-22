from pathlib import Path


MODEL_OUTPUT = Path("models/random_forest.joblib")


def train() -> None:
    MODEL_OUTPUT.parent.mkdir(parents=True, exist_ok=True)


if __name__ == "__main__":
    train()
