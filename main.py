"""Write one instant-noodle pack's Yelp review to /output/entry.txt.

The scene is a confession, not a complaint about being boiled. At
2:03 a.m., on his third packet this week, the owner tells the pack
things his therapist charges $180 an hour to hear. The pack is the
cheaper listener by exactly the price of itself: 59 cents. So the
review's verdict is not that he eats noodles at night, but that he
has found a confessional that cannot repeat anything, because the
last clause removes the witness the only way a packet can be
removed. The star row comes first so the Yelp shape reads before
the confession starts, and nothing follows the payoff.
"""

import os

LINE = (
    "★★☆☆☆ At 2:03 a.m., on his third packet this week, he told me "
    "things his therapist charges $180 an hour to hear — then paid "
    "59 cents and ate the evidence."
)

EXPECTED_CHARS = 154


def main() -> None:
    # Gate: one UTF-8 line of 1 to 199 characters, not only whitespace.
    # Pinning the exact length means any edit to the winning line has
    # to re-run the duel instead of drifting in unnoticed.
    assert len(LINE) == EXPECTED_CHARS
    assert 1 <= len(LINE) <= 199
    assert LINE.strip() == LINE and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
