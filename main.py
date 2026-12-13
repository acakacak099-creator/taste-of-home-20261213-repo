"""Taste of Home: One Line, One Trick — one dish, one trick, written to /output/entry.txt."""

import os

ENTRY = (
    "Mom's beef rendang: simmer the coconut milk down until the oil splits "
    "and the beef fries dark, glossy and caramel-edged in its own fat — "
    "then steal one spoonful before anyone sits down."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
