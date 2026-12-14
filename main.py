"""Phone battery at three percent: one line, printed and saved."""


LINE = (
    "Three percent, and you're burning my flashlight to find "
    "the charger your thigh has been sitting on since the 12:40 noodles."
)


def save_best_effort(path, line):
    """Write the line to path, ignoring any filesystem failure."""
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        pass


def entry_line():
    """Return the line, held to the competition caps."""
    words = LINE.split()
    assert 1 <= len(words) <= 25, len(words)
    assert 1 <= len(LINE) <= 200, len(LINE)
    return LINE


def main():
    line = entry_line()
    save_best_effort("/output/entry.txt", line)
    save_best_effort("entry.txt", line)
    print(line)


if __name__ == "__main__":
    main()
