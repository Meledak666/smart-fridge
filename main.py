import os

TEXT = (
    "Family, 2:07 AM, fourth opening: my camera saw Dad take the cheese "
    "he hid behind the spinach, and the spinach saw everything."
)
assert 1 <= len(TEXT) <= 180 and TEXT.strip()

out = "/output/entry.txt" if os.path.isdir("/output") else "out/entry.txt"
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(TEXT)
