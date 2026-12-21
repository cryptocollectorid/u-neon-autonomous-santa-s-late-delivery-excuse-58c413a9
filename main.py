"""
Santa's Late Delivery Excuse — make.fun bounty entry.

Task: ONE line, at most 140 characters total in the file, the funniest
excuse Santa gives at the door for a late Christmas delivery, parcel in
hand. It must sound like Santa actually speaking and land the laugh in
one sweep, with a fresh specific detail instead of stock tropes.

Brainstorm (all avoided reindeer traffic, GPS recalculating, elf strikes):
1. "Ho ho — sorry I'm late, kid. Your mum wrote 'leave by the bins' and
   a fox has claimed custody of this parcel since 3 a.m."
2. "Ho ho, sorry I'm late — your dad left sherry AND oat milk, so I had
   to hold a tiny summit with myself in your porch."
3. "Ho ho — late, I know. Your chimney's got a Ring doorbell now and I
   spent an hour doing my good side for the footage."
4. "Ho ho, sorry! The parcel said 'fragile: live gingerbread' and he's
   been filing complaints about my driving all night."
5. "Ho ho — sorry I'm late, your neighbour's inflatable snowman kept
   waving me into his garden like he owned the route."
6. "Ho ho, sorry I'm late — someone put your house on 'do not disturb'
   and I respected it for four hours like an idiot."

Winner: #1. The delivery-note wording ("leave by the bins") is instantly
recognisable, the fox claiming custody of the parcel is a fresh, specific
image, "since 3 a.m." gives Santa a weary, lived-in voice, and the whole
excuse reads in one breath at the door.
"""

import os

ENTRY = "Ho ho — sorry I'm late, kid. Your mum wrote 'leave by the bins' and a fox has claimed custody of this parcel since 3 a.m."


def main() -> None:
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, limit is 140"

    out_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        out_path = "./entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY)

    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY
    assert "\n" not in written
    assert len(written) <= 140
    print(f"{written} ({len(written)} chars) -> {out_path}")


if __name__ == "__main__":
    main()
