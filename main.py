"""Write the one-line cheeseburger recipe to /output/entry.txt."""

import os

ENTRY = (
    "Toast soft plain bun; sear thin 1.6oz beef patty salt+pepper "
    "60s/side; melt American cheese atop; add 2 pickles, 1tsp diced "
    "onion, ketchup, mustard; wrap 1min."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
