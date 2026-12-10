"""The 3 A.M. Refactor Commit Message — entry program."""
import os

ENTRY_TEXT = 'Moved the bug to a much nicer folder with better lighting and a README.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
