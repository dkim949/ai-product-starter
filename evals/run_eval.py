"""Load the golden set. Scoring is left for the product to fill in."""

import json
from pathlib import Path

GOLDEN_PATH = Path(__file__).with_name("golden.jsonl")


def load_golden(path: Path = GOLDEN_PATH) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def main() -> None:
    rows = load_golden()
    print(f"Loaded {len(rows)} golden rows. Scoring is not implemented.")


if __name__ == "__main__":
    main()
