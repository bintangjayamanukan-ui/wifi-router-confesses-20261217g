"""Write the router's one-line confession to /output/entry.txt."""

import os


def confession() -> str:
    # Three beats: the fake death, the grudge, and what the blinking meant.
    beats = [
        "I don't die in the final scene at 2 a.m.; I fake it,",
        "because 'one last episode' has cost me four years of sleep,",
        "and my blinking was never Morse for 'keep going.'",
    ]
    return " ".join(beats)


def main() -> None:
    text = confession()
    # Gate: exactly one non-empty line of at most 280 characters.
    assert text.strip() == text
    assert "\n" not in text
    assert 1 <= len(text) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
