"""Funniest Error Message for Real Life: one-line entry.

Revision: keep the 404 framing, then escalate through restart and
cache-clearing -- the two fixes everyone suggests -- before landing
on the only real fix, getting out of bed.
"""
from pathlib import Path
ENTRY = 'Error 404: Motivation not found; please restart Monday, clear your cache of excuses, and try getting out of bed again.'
LIMIT = 200
assert ENTRY.strip()
assert len(ENTRY) <= LIMIT, len(ENTRY)
assert len(ENTRY.split()) <= 25
assert "\n" not in ENTRY
def main():
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
# Entry gate validated above before writing /output/entry.txt.
if __name__ == "__main__":
    assert ENTRY.strip() and len(ENTRY.split()) <= 25
    main()
