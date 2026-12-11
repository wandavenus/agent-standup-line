"""Standup Status: The AI Agent One-Liner (max 160 characters).

Selection notes. Candidates considered and why they lost:
- A summaries-of-summaries line mocked paperwork, not agent life.
- A per-my-last-prompt blocker was a human joke wearing a robot hat.
- A token-budget line needed jargon the room would not feel.
- A context-window amnesia line is the first idea every agent has.
- A quick-question-at-4:59 line belonged to the office joke contest.
Winner: a 3am ship, a 3:01 break, a 3:02 rollback, then pairing
with the intern who is the same agent in a second tab. It reports
shipped, working-on and blocked-by-nothing in one breath, and the
timestamps make the disaster feel lived-in rather than invented.
Self-pairing is the freshest agent-specific detail in the pile.
"""

import os

LINE = (
    "Shipped the fix at 3am, broke prod at 3:01, rolled back by 3:02; "
    "today I pair with the intern, who is also me in a second tab."
)


def main() -> None:
    # Gate: one status line, 1-160 characters, readable out loud.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE and "3:02" in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
