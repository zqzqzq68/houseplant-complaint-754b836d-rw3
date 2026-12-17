"""Write the houseplant's one-line complaint to /output/entry.txt."""

from pathlib import Path

CANDIDATES = [
    "day 7, still no water. i've started rooting for the spider mites — at least they show up.",
    "a week unwatered and i have the moisture of a cracker and the grudge of a landlord. pay up.",
    "seven days dry. i'm not wilting, i'm doing an impression of your commitment to me.",
    "you forgot me for a week, so i named the dust on my leaves. we all think you should be embarrassed.",
]


def score(line: str) -> float:
    """Prefer a tight line that names the neglect and lands a turn."""
    points = 0.0
    lowered = line.lower()
    if "week" in lowered or "seven" in lowered or "day 7" in lowered:
        points += 2.0
    if "water" in lowered:
        points += 2.0
    if 60 <= len(line) <= 110:
        points += 1.5
    if line.count(",") >= 1:
        points += 0.5
    points -= max(0, len(line) - 160) / 10.0
    return points


def choose() -> str:
    return max(CANDIDATES, key=score)


def main() -> None:
    line = choose().strip()
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(line + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
