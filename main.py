"""One line: the funniest reason for running late, to /output/entry.txt."""

import os

LINE = (
    "I'm late because the bus driver saw me running for his stop and "
    "treated it as a race he intended to win."
)


def main() -> None:
    assert len(LINE) <= 140, "keep the excuse to one short line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
