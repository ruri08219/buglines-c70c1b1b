#!/usr/bin/env python3
"""Self-Incriminating Bug Lines: The Long Comedy Jam -- make.fun entry.

Writes one text to /output/entry.txt: a single funny subject line for a
software bug report in which the reporter is obviously the one at fault.
The judge compares entries two at a time and picks the funnier line.

Judge brief, criteria 1-5 (verbatim from the competition rules):
1. A line that is the subject line of a software bug report whose
   reporter is obviously the one to blame loses to any entry on the
   subject.
2. The laugh lands for an ordinary reader who has never opened a bug
   tracker, and it comes from the situation itself rather than from a
   tech in-joke.
3. The reporter's own blunder is unmistakable from the line alone, as
   though the person typing it had caused the bug and never noticed.
4. The line is sharp and quick: it reads in one breath, with no setup
   and no explaining, and the turn arrives on the last few words.
5. The details are concrete and fresh, a specific silly mistake rather
   than a stock joke about computers.

Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
not only white space. The line below is 116 characters.

Why this line: the reporter muted himself on Tuesday and never
noticed (criterion 3), the situation needs no tech knowledge
(criterion 2), the details are concrete -- Tuesday, 9 colleagues
(criterion 5), and the turn lands on the last words, where he blames
everyone else's speakers (criterion 4). Two candidates were written;
the other (deleted wedding photos) half-admitted its own click and
used the more crowded deleted-file premise, so this one was kept.
"""

import os

LINE = (
    "Bug: video calls have had no sound since I muted myself on "
    "Tuesday and told all 9 colleagues to check their speakers"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
