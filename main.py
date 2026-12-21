"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence — the backup plan for when the Wi-Fi dies
completely — to entry.txt inside MAKEFUN_OUTPUT_DIR (fallback /output).
Deterministic, no network.
"""

import os

SENTENCE = (
    "When the Wi-Fi dies, we play Monopoly for real rent money, "
    "and by 9 p.m. my daughter owns the bathroom and charges me "
    "$2 per flush."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
