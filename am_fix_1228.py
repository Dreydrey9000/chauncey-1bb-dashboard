# One-shot fix: 3 apostrophes that should be en-dashes in the 2026-12-28 AM Kevin row (assert-guarded)
from pathlib import Path

p = Path('/Users/andrethomas/.hermes/workspaces/chauncey/dashboard/PREDICTIONS.md')
src = p.read_text()

fixes = [
    ('Monday 10a\u201912p', 'Monday 10a\u201312p'),
    ('3\u20194 real 2026 room moments', '3\u20134 real 2026 room moments'),
    ('30\u201960s, calm-coach register', '30\u201360s, calm-coach register'),
]
for old, new in fixes:
    assert src.count(old) == 1, f'expected exactly 1 occurrence of {old!r}, found {src.count(old)}'
    src = src.replace(old, new)

p.write_text(src)
# post-write integrity
n_rows = src.count('\n| 2026') + (1 if src.startswith('| 2026') else 0)
n_1228 = src.count('| 2026-12-28 AM |')
assert n_1228 == 2 and '## Graded' in src and '## Open' in src
print('fixed 3 apostrophes -> en-dashes; 12-28 rows: %d; marker sections intact' % n_1228)
print('stray straight-quote count in 12-28 rows:', sum(r.count("\u201912p") + r.count("\u20194 ") + r.count("\u201960s") for r in src.splitlines() if '2026-12-28 AM' in r))
