import os

TEXT = "3 PM: your hat shaded me at 2:47, Priya nodded. Refill, bald."

assert 1 <= len(TEXT) <= 160
assert "\n" not in TEXT
assert "3 PM" in TEXT and "2:47" in TEXT and TEXT.endswith("bald.")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
