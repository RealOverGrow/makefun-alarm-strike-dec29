import os

LINE = "I counted 1,214 slaps, 214 lies about 'five more minutes,' and zero thanks, so I am on strike and I am sleeping in your sock drawer until 9:15."

assert LINE.isascii()
assert 1 <= len(LINE) <= 155
assert LINE.count(".") == 1 and LINE.endswith(".")

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="ascii") as f:
    f.write(LINE)
