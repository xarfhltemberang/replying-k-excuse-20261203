"""Write the one-line excuse entry."""

import os

ENTRY = (
    "Sorry, I was trapped under my cat, who had fallen asleep on my chest "
    "like a furry weighted blanket, and 'k' was the only letter I could "
    "reach without waking the tiny landlord."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
