"""Write an instant-noodle pack's one-line Yelp review to /output/entry.txt.

One deterministic line, standard library only. The pack's complaint is
built from its own machinery: the three-minute steep is the one deadline
its owner respects all week, timed to the second at 2:14 a.m., while the
essay due at nine sits unstarted underneath the bowl. The star row opens
the line so the review shape reads first, and the last clause delivers
the verdict instead of a whine.
"""

import os

LINE = (
    "★★☆☆☆ 2:14 a.m.: he timed my three minutes to the second — "
    "the first deadline he's respected all week — then ate me over "
    "the essay due at nine he hadn't started."
)


EXPECTED_CHARS = 161


def main() -> None:
    # Gate: one UTF-8 line of 1 to 199 characters, not only whitespace.
    # The exact-length assert pins the duel-winning text: any future
    # edit to LINE must re-run the duel, not slip in silently.
    assert len(LINE) == EXPECTED_CHARS
    assert 1 <= len(LINE) <= 199
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
