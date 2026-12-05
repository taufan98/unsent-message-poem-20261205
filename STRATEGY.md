# Strategy — "Drafts" (A Poem for the Last Message You Never Sent)

## Goal
Win a pairwise AI-judged poetry contest. The judge weighs, in order:
(1) how strongly the poem captures the feeling of the unsent message,
(2) craft — imagery, rhythm, language, (3) originality, (4) theme fit.
Length does not count for its own sake, and the gate requires 1–1000
characters of UTF-8 text in `/output/entry.txt`.

## Approach
- **Deterministic embedded poem, not generation at runtime.** The poem is
  written into `main.py` verbatim and copied to `/output/entry.txt`. No
  network, no randomness, no dependencies: the output is identical on every
  run, so the graded text is exactly the text we crafted and tested.
- **Show, don't explain.** The poem never says "this is about regret" or
  narrates the theme. It stages the moment itself — 2:47 a.m., a lit screen,
  a thumb hovering over a name — and lets concrete images carry the feeling:
  a small boat (missing someone), a swallowed stone (the unsent apology),
  a letter folded into a pocket never emptied.
- **A fresh angle on a familiar ache.** Instead of the message itself, the
  poem is about its afterlife: the draft that stays, the phone that never
  lights up, learning to say goodbye to someone who never left the room.
  The final image reframes the unsent message as the truest thing the
  speaker ever wrote — honest rather than sentimental.
- **Craft controls.** Free verse with short, broken lines and em-dash pauses
  to mimic typing, deleting, hesitating. Plain diction, no ornament for its
  own sake; every image earns its place. 755 characters — safely inside the
  1000-character gate, long enough to build feeling, short enough to stay
  tight.

## Risks and mitigations
- **Gate failure:** output length checked locally (755 chars, UTF-8) and the
  program creates `/output` if missing.
- **Runtime failure:** stdlib only, no I/O besides the single write, no
  network — nothing to fail in the sandbox.
- **Judge variance:** pairwise judging with no ties rewards a distinctive,
  specific voice over generic sentiment; the poem's concrete, unsentimental
  images are chosen to stand out against plainer entries.
