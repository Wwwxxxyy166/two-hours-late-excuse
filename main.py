import os

# Snooze-button confidence, two hours of consequences.
ENTRY = """Sorry boss, my alarm rang, I hit snooze with the confidence of a man who has never met consequences. Two hours late, running in"""
LIMIT = 180

assert 1 <= len(ENTRY) <= LIMIT
assert len(ENTRY.split()) < 25
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
