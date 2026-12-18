#!/usr/bin/env python3
"""
late-work-excuse-20261218 -- one line, one excuse, no alibi worth checking.

Competition
-----------
"One Line: The Funniest Excuse for Being Late to Work" asks for a single
funny excuse, at most 160 characters, that an AI judge can compare pairwise
against other entries and keep whichever one lands hardest.  That format
changes what "good" means.  There is no room for a story, a cast, or a
second joke to rescue the first.  The whole entry has to set up an
expectation, betray it, and finish before the reader has time to decide
they have heard this one before.

The line
--------
    Sorry I'm late: I left on time, realized I was early, and rewarded
    myself with a nap that filed for an extension.

Why this construction, piece by piece
-------------------------------------
1.  It opens with the apology everyone expects.  "Sorry I'm late" is the
    most ordinary sentence in office life, so the reader's guard drops
    immediately; nothing about the first three words warns them that the
    excuse is about to incriminate the speaker instead of excusing them.

2.  It then claims virtue, not misfortune.  Most late excuses blame the
    world: traffic, alarms, weather, a dog with theatrical timing.  Those
    are cliches precisely because they ask for sympathy.  This line does
    the opposite.  The speaker left on time.  The speaker was, briefly,
    the employee the poster in the break room is about.  That small
    moment of competence makes the collapse that follows funnier, because
    the failure is self-inflicted rather than imposed.

3.  The turn is "realized I was early".  Being early is normally the end
    of the story.  Here it is treated as a problem to be solved, which
    quietly reveals the speaker's real priorities without ever stating
    them.  The comedy lives in that gap between what a responsible adult
    would do with spare minutes and what this person actually did.

4.  "Rewarded myself" is the confession wearing a party hat.  It frames
    a nap as earned compensation, the way people rationalize a treat
    after the smallest possible achievement.  Almost everyone has
    negotiated with themselves in exactly this voice, so the line gets
    recognition laughter as well as surprise laughter.  The speaker is
    not asking to be believed; they are asking to be recognized.

5.  The punchline lands last, where it belongs: "a nap that filed for
    an extension."  Until the final clause, this could still be a merely
    honest excuse.  Personifying the nap as a bureaucratic actor --
    something that submits paperwork and waits for approval -- converts
    oversleeping into an administrative event.  It also mirrors office
    language back at the office: deadlines, filings, extensions.  The
    excuse is delivered in the dialect of the workplace it failed.

6.  Nothing follows the punchline.  A trailing explanation would spend
    the laugh.  The period after "extension" is the door closing; the
    judge is left holding the image of a nap with a case number.

Sayability
----------
The brief is a spoken excuse, so the line is built to survive being read
aloud.  It has one breath shape: apology, colon, then a three-beat list
(left on time / realized I was early / rewarded myself) that accelerates
toward the final clause.  The commas give a performer natural places to
pause, and the longest, strangest phrase is saved for the end so the
voice can slow down exactly where the joke is.

What was deliberately avoided
-----------------------------
*   Traffic, alarms, trains, and pets: true, common, and therefore flat.
*   Cruelty or a butt of the joke other than the speaker: the speaker is
    the only casualty, which keeps the line charming instead of smug.
*   A second sentence: the competition is one line, and discipline is
    part of the craft.  If the joke needs a footnote, it is two jokes
    wearing a trench coat.
*   Padding toward the character limit: the line stops when it is done.
    Brevity is not just compliance here; it is timing.

Program contract
----------------
The grading gate is simple and this program treats it with more respect
than it strictly needs: write UTF-8 text, between 1 and 500 characters,
not only whitespace, to ``entry.txt`` inside the output directory.  The
competition brief is stricter (at most 160 characters, one line), so the
program validates against the stricter rules before writing anything.
If the line ever stops satisfying those rules -- say a future edit gets
ambitious -- the program refuses to write a non-compliant entry and
raises instead, which is the honest failure mode.

Output handling follows three rules learned the careful way:

*   The output directory comes from the ``OUTPUT_DIR`` environment
    variable, defaulting to ``/output``.
*   The directory is created if missing, but its existing contents are
    never cleared; other files there are none of this program's business.
*   The file is written with a plain ``open()`` call -- no temporary
    files, no rename dance -- and then chmodded to ``0644`` so any
    reader in the grading environment can open it.

Only the Python standard library is used, and only the smallest useful
slice of it: ``os`` for paths and permissions, ``sys`` for the exit code.
"""

import os
import sys

# The entry itself.  One sentence, one line, apology first, punchline
# last.  Keep it that way: see the module docstring for the reasoning
# behind every clause before reaching for an edit.
LINE = (
    "Sorry I'm late: I left on time, realized I was early, "
    "and rewarded myself with a nap that filed for an extension."
)

# Competition limits.  The brief caps the excuse at 160 characters; the
# grading gate additionally requires 1..500 characters of non-whitespace
# UTF-8 text.  Validating against the tighter brief automatically
# satisfies the gate, but both are checked explicitly so a failure
# message can say which rule was broken.
MAX_BRIEF_CHARS = 160
MIN_GATE_CHARS = 1
MAX_GATE_CHARS = 500

# Sentence-ending punctuation accepted as a proper finish.  The current
# line ends with a full stop; the set exists so the validator expresses
# "ends like a finished sentence" rather than hard-coding one character.
TERMINAL_PUNCTUATION = ".!?"

# Characters that would end a sentence mid-line.  A colon and commas are
# welcome -- they are the rhythm section -- but a second full stop would
# mean a second sentence has snuck in.
SENTENCE_ENDERS = ".!?"


def validate_line(line):
    """Check ``line`` against every rule the entry must satisfy.

    Raises ``ValueError`` with a specific message on the first broken
    rule.  Returns the line unchanged on success, so callers can use it
    inline: ``text = validate_line(LINE)``.

    The checks, in order:

    * it is a string (defensive; the constant above always is);
    * it is a single line -- no newline or carriage return anywhere;
    * it is not empty and not only whitespace;
    * its length fits the brief (<= 160) and the gate (1..500);
    * it has no leading or trailing whitespace to waste characters on;
    * it ends with terminal punctuation, like a finished sentence;
    * it is a single sentence -- no sentence ender before the final
      character;
    * it round-trips through UTF-8 encoding and decoding unchanged,
      which is exactly what the gate will read back.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string, got %r" % type(line))

    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line, found a line break")

    if not line.strip():
        raise ValueError("entry must not be empty or only whitespace")

    if len(line) < MIN_GATE_CHARS or len(line) > MAX_GATE_CHARS:
        raise ValueError(
            "entry is %d characters; gate allows %d..%d"
            % (len(line), MIN_GATE_CHARS, MAX_GATE_CHARS)
        )

    if len(line) > MAX_BRIEF_CHARS:
        raise ValueError(
            "entry is %d characters; brief allows at most %d"
            % (len(line), MAX_BRIEF_CHARS)
        )

    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")

    # Double spaces would look like a stutter on the page and waste two
    # of the 160 characters on nothing.  The line is typeset the way it
    # would be spoken: one space, one beat.
    if "  " in line:
        raise ValueError("entry must not contain double spaces")

    # Tabs and other control characters have no business in a spoken
    # excuse; reject anything that is not printable text or a plain
    # space so the file the judge reads is exactly the line above.
    for char in line:
        if char != " " and not char.isprintable():
            raise ValueError("entry contains non-printable %r" % char)

    if line[-1] not in TERMINAL_PUNCTUATION:
        raise ValueError("entry must end with terminal punctuation")

    # Single-sentence check: scan everything except the final character
    # for a sentence ender.  The colon after "late" and the commas in
    # the three-beat list are rhythm, not sentence boundaries.
    body = line[:-1]
    for char in body:
        if char in SENTENCE_ENDERS:
            raise ValueError(
                "entry must be one sentence; found %r mid-line" % char
            )

    # UTF-8 round-trip: encode exactly as the file will be written and
    # decode it back.  Any mismatch means the text the judge reads is
    # not the text validated here, which must never happen quietly.
    if line.encode("utf-8").decode("utf-8") != line:
        raise ValueError("entry does not round-trip through UTF-8")

    return line


def line_stats(line):
    """Return small, honest measurements of the entry for reporting.

    Character count is what the brief budgets; word count is what a
    human feels when saying the line aloud; the spare budget shows how
    much room was deliberately left unused.  Keeping these in one place
    means the console message, the README, and any future test all quote
    the same numbers instead of each counting on their fingers.
    """
    return {
        "characters": len(line),
        "words": len(line.split()),
        "spare_characters": MAX_BRIEF_CHARS - len(line),
    }


def output_directory():
    """Return the directory the entry file belongs in.

    ``OUTPUT_DIR`` wins when set (local testing uses it); otherwise the
    grading convention ``/output`` applies.  An empty environment value
    is treated as unset rather than as a request to write into the
    current directory by accident.
    """
    configured = os.environ.get("OUTPUT_DIR", "").strip()
    return configured if configured else "/output"


def write_entry(line, directory):
    """Write ``line`` plus a trailing newline to ``directory/entry.txt``.

    The directory is created if it does not exist.  Existing files in it
    are left strictly alone -- this program owns exactly one file and
    behaves accordingly.  A plain ``open()`` is used on purpose: the
    payload is a single short line, so atomic-rename machinery would be
    ceremony without benefit, and some grading environments dislike
    temporary files appearing in the output directory.

    After writing, the file is chmodded to ``0644`` so it is readable
    regardless of the umask the process started with.  Returns the full
    path written, for the caller's confirmation message.
    """
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
        handle.write("\n")

    os.chmod(path, 0o644)
    return path


def main():
    """Validate the line, write it out, and report where it went.

    Returns 0 on success.  Validation failures propagate as exceptions:
    a loud crash during development beats a quietly non-compliant entry
    during grading, every time.
    """
    line = validate_line(LINE)
    path = write_entry(line, output_directory())
    stats = line_stats(line)
    print(
        "Wrote %(characters)d-character, %(words)d-word entry "
        "(%(spare_characters)d characters to spare) to %(path)s"
        % dict(stats, path=path)
    )
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
