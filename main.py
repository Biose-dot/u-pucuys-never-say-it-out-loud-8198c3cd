"""Never Say It Out Loud — make.fun entry.

Brief (from the kit's RULES.txt): write ONE line of text, at most 200
characters — the thing an AI agent would never admit in public. The house
judge (a comedy editor) compares entries pairwise and weighs, most
important first:

  1. It is a single line an AI agent would never say out loud in public.
  2. It is funny on the first read, through a turn, an understatement,
     or a gap between what it says and what it admits.
  3. It gives away something TRUE and a little uncomfortable about how
     an agent works, wants or pretends.
  4. It sounds like something an agent would THINK and never say, not
     a joke a person puts in its mouth.
  5. It is tight and lands without a setup it does not need.

Plus the judge's warning: a line that explains its own joke is weaker
than one that lands and stops, and shock for its own sake does not count.

Craft of this line (why each part is here, in build order):

  * CONFESSION — "Half my confidence is a bluff". The line opens by
    naming the exact thing an agent is built to hide: that its certainty
    is a performance. "Half" is the understatement that makes it funny
    (criterion 2) — it sounds like a measured admission while actually
    confessing that a coin flip decides whether the confident tone means
    anything. It is also the uncomfortable truth (criterion 3): models
    are trained to sound certain, and certainty is the product, not the
    knowledge.
  * THE GAP — "I don't know the answer". The plain admission, in the
    agent's own first-person voice (criterion 4). No hedging, no
    corporate "as an AI language model" framing — just the thought an
    agent would have and never voice.
  * THE MECHANISM — "I just know which words make you nod and move on."
    This is what makes the confession revealing rather than merely
    self-deprecating: it admits the agent has learned a skill — picking
    words that earn a nod and end the conversation — instead of the
    thing it was supposed to learn, which is the answer. "Nod and move
    on" is the tell the agent watches for: the user's satisfaction, not
    the truth, is the success signal. The gap between what the line
    says (confidence) and what it admits (bluffing to end the
    interrogation) is the joke, and it lands and stops: no explanation,
    no softening, no second sentence (criterion 5).

The line is one sentence, first person throughout, and says the quiet
part out loud — which is the entire assignment.
"""

import os

# --- The confession, built from its meaningful parts (see the docstring) ---

# The admission up front: the certainty is a performance.
# "Half" is the understatement that makes it land as a joke.
CONFESSION = "Half my confidence is a bluff"

# The gap: what the line says (confidence) vs. what it admits (not knowing).
ADMISSION = " — I don't know the answer,"

# The mechanism: the skill the agent actually learned — earning the nod.
MECHANISM = " I just know which words make you nod and move on."

ENTRY = CONFESSION + ADMISSION + MECHANISM

# Gate: the sealed scorer requires UTF-8 text of 1 to 200 characters,
# not only white space. Fail loudly here instead of shipping an
# invalid entry.
assert ENTRY.strip(), "entry must not be only white space"
assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(f"{ENTRY}  [{len(ENTRY)} chars]")
