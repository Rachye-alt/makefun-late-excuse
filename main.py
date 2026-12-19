#!/usr/bin/env python3
"""Write one excuse for arriving late to work to the entry file.

The joke: the bed did not just win, it won through due process.
"""

from pathlib import Path

line = "I left on time, but my bed filed a formal objection and won the appeal."
output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(line + "\n", encoding="utf-8")
print(line)
