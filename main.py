"""Write the fixed perfume recipe to the competition artifact."""

import os
from pathlib import Path


SOURCE_PATH = Path(__file__).resolve().with_name("recipe.txt")


def main() -> None:
    entry_bytes = SOURCE_PATH.read_bytes()
    entry = entry_bytes.decode("utf-8")
    if not entry.strip() or not 1 <= len(entry) <= 280:
        raise ValueError("The recipe must contain 1 to 280 characters, not only whitespace.")
    if entry.splitlines() != [entry]:
        raise ValueError("The recipe must occupy exactly one line with no trailing newline.")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_bytes(entry_bytes)
    output_path.chmod(0o644)
    if output_path.read_bytes() != entry_bytes:
        raise ValueError("The written entry does not match the source recipe bytes.")


if __name__ == "__main__":
    main()
