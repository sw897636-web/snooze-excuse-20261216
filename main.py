import os

LINE = "My boss keeps saying anyone could do my job. I hit snooze to give anyone a nine-minute head start."


def main():
    assert 1 <= len(LINE) <= 120 and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
