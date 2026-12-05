"""Wi-Fi Roast — variant C (DROPS AT THE WORST SECOND), v2.

v2 change: "never drops during the boring bits" -> "never dies while I'm
doomscrolling" — a concrete, recognisable low-stakes activity instead of
a vague abstraction, so the contrast with the interview lands harder.
Ending sharpened: "like it planned the whole thing" — the punch now
accuses the Wi-Fi of intent, the twist that it times its betrayals
on purpose.
v5 change: "it waits for the last word" -> "it picks the last word" —
removes the waits/waiting repetition and gives the Wi-Fi active agency
(it CHOOSES the moment), and the freed bytes buy back "the second
they hang up" for "once they hang up": the timing is precise again.
FINAL: one concrete scene (job interview, last word, frozen face) +
one twist (the Wi-Fi waits offstage for its cue like a villain).
"""

import os

ENTRY = "My Wi-Fi never dies mid-doomscroll — it picks the last word of my interview, freezes my face mid-syllable, then reconnects the second they hang up, like it was waiting for its cue."

MAX_CHARS = 180


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
