"""Make the AI Judge Feel Proud: a family scene.

Entry for the make.fun bounty
u-shino-make-the-ai-judge-feel-proud-a-family-scene-ee2e3fa2.

The scene: a father still sets a place at Sunday dinner for a son
who moved out three years ago, and jokes that the boy will smell
the food from two streets away. Warm, heartfelt, a small wry turn,
one telling detail, and a whole small scene in a single breath.

The program writes the single scene to /output/entry.txt.
"""

import os

ENTRY = (
    "Dad still sets a place for my brother at Sunday dinner, even "
    "though he moved out three years ago. 'In case he smells the "
    "food from two streets away,' he says."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
