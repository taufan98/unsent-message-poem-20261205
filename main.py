#!/usr/bin/env python3
"""Write one original poem about the last message never sent.

Reads nothing, needs no network: the poem is embedded below and written
verbatim to /output/entry.txt as plain UTF-8 text.
"""

from pathlib import Path

POEM = """Drafts

2:47 a.m. The screen is the only light left in the room,
and my thumb hovers over a name I no longer call.

I wrote it three times. Each time
the words came back wrong — too much, too little,
a door half-opened in a house I no longer live in.

"I miss you" — I typed it first, then deleted it.
Missing someone is a small boat,
and I was afraid of what it would carry back.

Sorry is worse. It sits in my throat
like a stone I swallowed years ago:
still there, still smooth, still mine.

So the message stays, unsent —
the truest thing I have ever written,
a letter folded small enough
to fit a pocket I will never empty.

Somewhere, your phone never lights up.
Somewhere, I am still learning
how to say goodbye
to someone who never left the room.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(POEM, encoding="utf-8")


if __name__ == "__main__":
    main()
