"""Monday Ate My Alarm: one funny excuse line, 160 characters or fewer.

Judge brief, in order: (1) a funny one-line excuse for a Monday morning
disaster; (2) laugh on first read via a surprise turn, not a strained pun;
(3) specific and lived-in, not a generic late-for-work line; (4) whole joke
in one breath, no needless warm-up; (5) natural said out loud, like a text.
The best lines make a small disaster enormous and entirely the alarm's fault.

Drafts considered and killed:
- Alarm snoozed itself / quit / called in sick: the first idea everyone
  writes; no second turn, no personal cost.
- Three alarms held a meeting, decided I looked too peaceful, and texted
  my boss that I'd died: strong last word, but if the boss was told I died,
  who is this excuse being texted to? The logic wobbles on re-read.
- Alarm made me solve 47+38 to dismiss it and gave up: specific, but the
  punch is flat and the disaster stays small.
- Phone banished to a shoe across the room, still ringing at 9:12: visual
  and lived-in, but it needs too many words to set up and ends on the shoe,
  not on me.

Winner's structure: a lived-in fingerprint first (a 6:30 alarm whose label
insults its owner, a real habit of people who do not trust themselves), then
a second turn in which the alarm does the owner's whole morning better than
the owner -- gets up, makes coffee, answers the boss's call politely -- and
the personal punch lands in the final words: it now has my job. The disaster
is enormous, the fault is entirely the alarm clock's, and the speaker is the
coward the label always said he was.

Revision after testing version 1 (127 characters, gate-valid): it opened
"Sorry I'm late:", a generic warm-up the brief explicitly penalises, and
"answered my boss" was vaguer than the lived-in detail around it. The final
line drops the warm-up so the joke lands in one breath, makes it the boss's
call, and keeps "so politely" as the quiet second jab -- the alarm is not
just awake before its owner, it is nicer to the boss than its owner is.
Final line: 120 characters, 23 words, funniest words last.
"""

import os

LINE = (
    "My 6:30 alarm, labeled 'GET UP, COWARD,' got up, made coffee, "
    "and answered my boss's call so politely it now has my job."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
