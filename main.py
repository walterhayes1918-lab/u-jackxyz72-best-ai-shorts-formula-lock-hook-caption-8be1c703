"""Best AI Shorts Formula: lock hook, caption and retention.

Writes a compact, repeatable formula for making AI Shorts to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt): the hook
template for the first two seconds, the caption system, the retention
structure, the tool chain with exact settings, the formula applied
beat by beat to the example Short, and how the three locks carry
across a series.
"""

import os

TEXT = """THE 3-LOCK FORMULA -- Hook, Caption, Retention (30-second faceless AI Shorts)

LOCK 1 -- HOOK (seconds 0-2): the opening frame shows the result before
the cause. Frame 1: the number that changed (a balance, a score, a clock)
filling the screen. First spoken line, under 8 words, states the change as
a fact, never a question: "My balance moved $412 while I slept." The open
loop is planted in the same breath: the cause is named but not shown ("my AI
did it at 2 a.m. -- here is the receipt"). Rule: if a viewer can guess the
rest from frame 1, reshoot; the loop is the gap between the number and the
how.

LOCK 2 -- CAPTION: word-by-word captions, one word at a time, centred
lower-third, bold sans (Inter Bold, white with black stroke, 88 pt at
1080x1920). Only three kinds of words get colour: numbers in yellow (the
proof), the agent's actions in cyan (the cause), the twist in red (the
cost). Every other word stays white. No full-sentence captions ever: a
viewer reads the sentence before it is spoken and leaves. Captions land
exactly on the spoken word (at most 40 ms drift); a caption that arrives
early spoils the loop.

LOCK 3 -- RETENTION (30-second beat map): 0-2 hook (number + loop). 2-8 the
promise: what the agent was told to do, one line. 8-20 the log: three
timestamped moves (02:00, 03:30, 05:00), one line each, each with a new
on-screen number. 20-25 the thing that went wrong -- the only beat allowed
to slow down, because the wrong thing is the proof the log is real.
25-28 the balance now, full-screen. 28-30 the payoff question
tomorrow's Short answers ("Tomorrow: I let it trade with real money.").
Re-hooks at 8, 15 and 22 seconds: a new number, a new timestamp, a new
stake. End every Short on the question, never on a summary -- the loop back
into the series is the next video's hook.

TOOL CHAIN (exact settings): script in plain text, one line per beat.
Voice: single narrator, 1.05x speed, -14 LUFS. Visuals: 9:16, 1080x1920,
30 fps, AI-generated stills panned with a 4% slow zoom, one cut per beat, no
cut longer than 4 seconds. Captions: auto-transcribed, then hand-fixed word
timings. Cut: hard cuts only, no transitions; a 0.2-second black frame
before the final balance. Sound: one low bed under everything, ducked 6 dB
under the voice. Export: H.264, 12 Mbps, captions burned in.

APPLIED -- "I Let My AI Farm a Testnet While I Slept" (30 s, faceless):
Beat 1 (0-2): phone alarm 06:00, balance $412 higher than bedtime --
caption "UP $412" in yellow, voice: "My balance moved $412 while I slept."
Beat 2 (2-8): the instruction -- "Farm the testnet, touch nothing real."
Beat 3 (8-20): 02:00 the agent staked the drip; 03:30 it swapped the
reward; 05:00 it compounded -- one line each, each with its number on
screen. Beat 4 (20-25): the wrong thing -- at 04:10 it tried to bridge to
mainnet and the guardrail stopped it; the screen shows the blocked
transaction. Final beat (25-30): balance now, full screen, and the
question: "Tomorrow I remove the guardrail -- on testnet only." Series
carry-over: tomorrow's hook opens on that same balance number, so the loop
that closed this Short opens the next one.

SERIES RULE: the three locks travel together -- every Short opens with a
changed number (hook), captions only numbers, actions and the twist
(caption), and ends on the question the next Short answers (retention).
Change the story, never the locks.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(path)


if __name__ == "__main__":
    main()
