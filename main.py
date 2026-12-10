"""Phone Dies at 1%: One-Line Joke Contest — make.fun entry program.

The joke works because it stages the two beats everyone has
actually lived at 1% and lets them collide. First the silent
beat: you look at the phone, the phone "looks" back, and both
sides know the screen is about to go black. Then the panic
beat: the goodbye text, typed fast, three letters doing the
work of a whole explanation. Calling that text a last will is
the turn — at 1%, "omw" really is the final document you get
to file before the lights go out, so the exaggeration reads
as accurate rather than random.

Chosen from a 10-candidate tournament scored blind against
the brief criteria in order (really a joke about the 1%
moment, lived-in familiar panic, surprising turn, tight
one-breath wording), a top-four pairwise bracket, and an
extra-mile rewrite that fused the two finalists — the
eye-contact image and the last-will punchline — into one
breath.

Format rules enforced before anything is written: exactly
one line, at most 120 characters (house cap under the
brief's one-line rule), UTF-8, not only whitespace. A
second, tighter breath gate at 110 characters keeps the
line inside one spoken breath, which is the brief's own
wording test. House
gates around those: the line must stage the 1% moment, keep
the eye-contact beat and the last-will turn, end on its
single sentence ender, and stay clear of stock angles
(generic "my phone died", battery puns with no panic).

Output: the line printed to stdout, and entry.txt inside
$MAKEFUN_OUTPUT_DIR (fallback /output).
Deterministic: no clock, no network, no randomness.
"""

import os
import sys

LINE = (
    "At 1%, my phone and I make eye contact like we both know "
    "how this ends, so 'omw' becomes my last will."
)
MIN_CHARS = 1
MAX_CHARS = 120

INVISIBLE = {
    "\u2028": "line separator",
    "\u2029": "paragraph separator",
    "\u200b": "zero-width space",
    "\u200c": "zero-width non-joiner",
    "\u200d": "zero-width joiner",
    "\u2060": "word joiner",
    "\ufeff": "byte-order mark",
    "\u00ad": "soft hyphen",
}


def brief_problems(text):
    problems = []
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(
            "text is %d chars, brief allows %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        problems.append("text is only whitespace")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as err:
        problems.append("text is not clean UTF-8: %s" % err)
    return problems


def joke_problems(text):
    problems = []
    if "At 1%" not in text:
        problems.append("joke must stage the 1% moment")
    if "eye contact" not in text:
        problems.append("joke must keep the eye-contact beat")
    if "last will" not in text:
        problems.append("joke must keep the last-will turn")
    if "'omw'" not in text:
        problems.append("joke must keep the goodbye text")
    lowered = text.lower()
    for trope in ("my phone died", "battery died", "lol",
                  "charger cable"):
        if trope in lowered:
            problems.append("joke leans on a stock angle: " + trope)
    if not any(ch.isalnum() for ch in text):
        problems.append("joke has no letter or digit")
    enders = [ch for ch in text if ch in ".!?"]
    if len(enders) != 1:
        problems.append("joke has %d sentence enders" % len(enders))
    elif text[-1] not in ".!?":
        problems.append("joke does not end on its ender")
    if len(text) > 110:
        problems.append("joke spends its breath: %d chars" % len(text))
    return problems


def tidiness_problems(text):
    problems = []
    if "\n" in text or "\r" in text:
        problems.append("joke spans more than one line")
    if text != text.strip():
        problems.append("joke is padded at an edge")
    if "  " in text:
        problems.append("joke carries a double space")
    for ch in text:
        if ch in INVISIBLE:
            problems.append("joke hides a " + INVISIBLE[ch])
        code = ord(ch)
        if code < 0x20 or 0x7F <= code <= 0x9F:
            problems.append("joke holds control U+%04X" % code)
    return problems


def inspect(text):
    return brief_problems(text) + joke_problems(text) + tidiness_problems(text)


def main():
    problems = inspect(LINE)
    if problems:
        for problem in problems:
            print("joke rejected: " + problem, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
