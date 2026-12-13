"""One deadpan excuse: a ritual nobody in traffic was allowed to rush."""

import os

LINE = (
    "Dad's prosthetic leg came off mid-crosswalk; the cop held all four "
    "lanes and carried it back like a fallen soldier: 'Nobody honks "
    "at a veteran.'"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
