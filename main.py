#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse — make.fun entry.

Prints exactly one line (<=200 chars): the excuse that comes right
after "it works on my machine" when it clearly does not work anywhere else.
"""

LINE = "It works on my machine \u2014 the one env var nobody documented lives in my .bashrc, and the demo died the second Sarah from sales started watching."

if __name__ == "__main__":
    assert "\n" not in LINE and len(LINE) <= 200, "entry must be one line of at most 200 characters"
    print(LINE)
