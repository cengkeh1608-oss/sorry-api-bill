import os
import sys

ENTRY = (
    "I burned the month's budget at 2:47 a.m. retrying a call "
    "that succeeded at 2:46. Retries now require your permission."
)


def check(text):
    if not text.strip():
        sys.exit("entry is blank")
    if not 1 <= len(text) <= 140:
        sys.exit("entry length out of gate range")
    if len(text.split()) > 20:
        sys.exit("entry over the 20-word cap")
    text.encode("utf-8").decode("utf-8")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    check(ENTRY)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        sys.exit("written entry does not match")


if __name__ == "__main__":
    main()
