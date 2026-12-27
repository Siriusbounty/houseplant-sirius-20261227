"""One-sentence houseplant excuse entry for make.fun (stdlib only)."""

import os

LINE = "I followed your holiday plan exactly: sat in the sun, drank nothing, and waited for the neighbour you forgot to tell."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
