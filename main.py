import os
import sys

LINE = "Dear diary, he tells me 'don't tell anyone' at least four times a day, to the one thing in this building that logs everything."


def valid(text):
    return (
        1 <= len(text) <= 280
        and text.strip() != ""
        and "\n" not in text
        and "\r" not in text
        # One single sentence: exactly one full stop, the line's own end.
        and text.count(".") == 1
        and text.endswith(".")
    )


def main():
    if not valid(LINE):
        sys.exit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE or not valid(written):
        sys.exit(1)


if __name__ == "__main__":
    main()
