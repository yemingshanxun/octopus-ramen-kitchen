"""Copy the octopus ramen illustration to /output/entry.png."""

import os
import shutil


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(os.path.join(here, "entry.png"), "/output/entry.png")
    os.chmod("/output/entry.png", 0o644)


if __name__ == "__main__":
    main()
