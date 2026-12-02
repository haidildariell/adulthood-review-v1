"""Adulthood, Reviewed in One Sentence.

Writes a single one-sentence product review of being an adult to
/output/entry.txt, exactly as the competition harness requires.
"""

import os

ENTRY = (
    "Would not recommend: I waited years to eat ice cream for dinner, "
    "and now I stand in the kitchen eating cereal over the sink."
)


def main() -> None:
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
