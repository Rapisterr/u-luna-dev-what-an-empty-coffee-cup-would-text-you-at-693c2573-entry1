"""Write the empty mug's 3 PM text (124 chars, gate 1-160) to /output/entry.txt."""

import os

LINE = (
    "Your mug, 3 PM: I'm not saying you're tired, but you just thanked "
    "the elevator. Refill me; I'll handle the being-awake part."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
