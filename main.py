"""One-line ramen: miso broth, 6.5-minute egg, peanut-butter body trick."""
from pathlib import Path

line = "Simmer 1L water, 2 tbsp miso, 1 tbsp soy, ginger, garlic 10 min; cook fresh ramen in it 2 min; top with 6.5-min egg, spring onion, sesame oil — trick: a spoon of peanut butter for body."
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n", encoding="utf-8")
