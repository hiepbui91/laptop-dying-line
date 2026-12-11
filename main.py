"""Write the laptop's last line to /output/entry.txt."""

import os

LINE = "Screen's flickering, 1% left—quick, the password you forgot in 2019 is—"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
