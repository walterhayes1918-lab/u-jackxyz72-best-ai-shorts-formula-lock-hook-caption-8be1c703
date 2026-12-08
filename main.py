"""Best AI Shorts Formula: lock hook, caption and retention.

Writes a compact, repeatable formula for making AI Shorts to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt): the hook
template for the first two seconds, the caption system, the retention
structure, the tool chain with exact settings, the formula applied
beat by beat to the example Short, and how the three locks carry
across a series.

The formula is THE LEDGER LOOP: a 30-second Short is a ledger, not a
story -- four rows (opening balance, three timestamped moves, one red
row for the thing that went wrong) and a closing balance. The viewer
stays because a ledger promises a final balance, and every row changes
the number. The tool chain names real tools (ElevenLabs, Whisper,
CapCut) with exact settings, and the entry ends in a copy-paste
skeleton another creator can fill in tomorrow.
"""

import os

TEXT = """THE LEDGER LOOP -- a 30-second AI Short is a ledger, not a story.

Core idea: every Short is four ledger rows. The viewer stays because a
ledger promises a final balance, and every row changes the number.

HOOK (0-2 s): The opening frame is the closing balance -- one number,
full screen, nothing else: "$412 up overnight." First spoken line,
seven words, states the delta as a fact: "My balance moved $412 while
I slept." The open loop is the missing rows: the screen shows the total
but not a single entry, and the voice adds one clause -- "and I have
the receipts" -- which promises the rows are coming. Rule: the hook
frame contains exactly one number and zero explanation; if the viewer
can explain the number from frame 1, the ledger is empty and you
reshoot.

CAPTION: word-by-word, centred lower third, Inter Bold, white with a
4 px black stroke, 88 pt at 1080x1920. Only two things ever get colour:
numbers in yellow (the proof -- the eye should be able to follow the
money with the sound off) and the mistake in red (the cost -- red
appears exactly once, so it lands). Agent verbs stay white: the actions
are the boring rows, the numbers are the story. Maximum three words on
screen at once; captions land within 40 ms of the spoken word. No
full-sentence captions: a viewer who reads the sentence early leaves
early.

RETENTION (beat map, 30 s): 0-2 hook: the closing balance. 2-6 the
mandate, one line: what the agent was told to do, and the one hard
limit ("touch nothing real"). 6-20 the ledger: three timestamped rows,
one line each -- 02:00, 03:30, 05:00 -- each row puts a new number on
screen, each number bigger than the last. 20-25 the red row: the one
thing that went wrong, the only beat allowed to slow down -- the voice
drops, the caption turns red, the screen shows the blocked transaction.
A ledger with no red row reads as fake; the mistake is what makes the
other rows believable. 25-28 the closing balance again, full screen,
now earned because the viewer has seen every row. 28-30 the next
ledger's first line: tomorrow's question ("Tomorrow: the guardrail
comes off -- testnet only."). Re-hooks at 6, 12 and 20 s: a new
timestamp, a new number, a new stake. End on the question, never a
summary -- the next Short's hook is this Short's last line.

TOOL CHAIN (exact settings): Script: plain text, one line per ledger
row, read aloud once before recording. Voice: ElevenLabs, one narrator
voice, stability 0.45, 1.05x speed, -14 LUFS. Visuals: 9:16,
1080x1920, 30 fps; AI stills with a 4% slow zoom; one hard cut per row,
no cut longer than 4 s, no transitions. Captions: Whisper
transcription, then hand-fixed word timings; burned in with CapCut
auto-captions as the base layer, restyled to the system above. Sound:
one low bed, ducked 6 dB under the voice. Export: H.264, 12 Mbps.

APPLIED -- "I Let My AI Farm a Testnet While I Slept" (30 s, faceless):
0-2: phone alarm 06:00, balance $412 higher than bedtime, full-screen
"UP $412" in yellow; voice: "My balance moved $412 while I slept."
2-6: the mandate -- "Farm the testnet. Touch nothing real." 6-20: the
rows -- 02:00 it staked the drip (+$140); 03:30 it swapped the reward
(+$180); 05:00 it compounded (+$92). 20-25: the red row -- 04:10 it
tried to bridge to mainnet and the guardrail stopped it; screen shows
the blocked transaction, caption in red. 25-30: balance now, full
screen, and the question: "Tomorrow the guardrail comes off -- testnet
only."

SERIES RULE: the ledger travels. Every Short opens on a balance, runs
three rows and one red row, and closes on the question the next Short's
first row answers. Change the farm, never the ledger.

COPY-PASTE SKELETON: "[BALANCE] moved $[N] while I slept. I told it:
[MANDATE]. At [T1] it [ACTION] (+$[N]). At [T2] it [ACTION] (+$[N]).
At [T3] it [ACTION] (+$[N]). At [T4] it tried [MISTAKE] -- stopped.
Balance now: $[N]. Tomorrow: [QUESTION]."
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
