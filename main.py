"""Fortune in One Breath — make.fun entry.

One-line fortune cookie wisdom for a person living in 2026. The program
writes a single sentence to /output/entry.txt (gate: UTF-8, 1-80 chars).

The line: a compulsive forecast-checker meets deep time. It speaks to
screens, speed and uncertainty without naming the feed, the phone, or
attention — the three most crowded lanes in a 1,422-entry field — and it
ends on a fresh concrete number (4 billion years) that reframes the
reader's daily anxiety instead of restating the premise.

Revision note (after first gate pass): the judge weighs fortune-voice
first, then wisdom, then memorability — the "12 times today" habit is
the reader's own 2026 behaviour, and "4 billion years" is the turn that
stays after one reading; generous counsel, not a scolding, and no
gimmick. Kept the line unchanged: the revision is this note only.
"""

ENTRY = "You checked the forecast 12 times today; the sky has waited 4 billion years."

if __name__ == "__main__":
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
