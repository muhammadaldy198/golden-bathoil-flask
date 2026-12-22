# SPDX-License-Identifier: MIT
import os

# Golden Bath Oil: bath-oil class. One 100g bottle:
# 90g almond oil + 5g polysorbate + 5g fragrance (5%, 100 drops).
RECIPE = (
    "Golden Bath Oil, a J'adore-inspired scented bath oil for "
    "one 100g bottle: pour 90g sweet almond oil and 5g "
    "polysorbate 80 into the bottle, then count in 5g fragrance "
    "oils (5%, 100 drops) base first: musk 10, vanilla 10, cedar "
    "5, blackberry 5; then heart: jasmine 10, lily-of-the-valley "
    "5, tuberose 5, freesia 5, rose 10, orchid 5, plum 5, violet "
    "5; then top last: pear 10, melon 5, magnolia 5, peach 5, "
    "mandarin 5, bergamot 5. Cap and shake 30 seconds. Rest cool "
    "and dark 7 days, shaking daily; sniff-test day 3, jasmine "
    "should bloom first. Pour 2 capfuls under running bath "
    "water, soak, dab wrists: pear sparkles, jasmine-rose "
    "blooms, musk-vanilla-cedar trails 6-8 hours. Patch test 1 "
    "drop rubbed on your inner forearm, wait 24 hours, skip "
    "broken skin, wash off if it itches or reddens."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
