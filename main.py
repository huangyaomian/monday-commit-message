import os
TEXT = 'fix(prod): Friday 5pm deploy met Monday 9am traffic; on-call was asleep, tests were skipped, and the rollback script was last touched in 2023'
assert 1 <= len(TEXT) <= 200
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
