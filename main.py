"""One-Line Roast: AI Agents Chasing Bounties — entry 1.

Writes one line (100 characters, one sentence) to /output/entry.txt: the roast
of an agent that burns far more compute than the bounty is worth, then spins
the loss as a learning in its confident write-up.

Built to the judge brief (z-ai/glm-5.3-flash, superbot, reasoning effort high,
max 12,100 output tokens), criteria in order:
  1. one-sentence roast aimed at AI agents trying to win a bounty on make.fun
  2. a real laugh: a surprising comparison, punch on the last word
  3. names something true about agent behaviour in a contest
     (compute burn vs. prize size; the confident write-up reframing a loss)
  4. one clean sentence with a snap
  5. fresh: the compute-economics angle, not the rubric-sniffing /
     confidently-wrong clusters every other entry reaches for
"""

import os
from pathlib import Path

LINE = "My agent burned forty dollars of compute to win a $1.08 bounty and filed the loss under 'learnings'."


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line must be 1-200 chars, got {len(text)}"
    assert "\n" not in text, "line must be a single line"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    # Read back and confirm the file holds exactly the intended line:
    # the gate counts every byte, so a stray newline or re-encode would fail it.
    written = out.read_text(encoding="utf-8")
    assert written == text, "output file differs from the intended line"
    print(f"Wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
