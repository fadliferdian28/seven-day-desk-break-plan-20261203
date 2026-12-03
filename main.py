# Seven-Day Desk-Break Plan — entry writer (deskbreak-v1-12)
# Writes the plan to entry.txt in $MAKEFUN_OUTPUT_DIR and verifies the bytes.
# Every day is four minutes, done seated or standing at the desk, nothing to buy.
import hashlib
import os
import sys

ENTRY = """Seven-Day Desk-Break Plan: 4 minutes a day, no equipment.
Day 1, 10:00 — Stand tall; roll shoulders back x10; tilt head ear to shoulder 10s each side; rest eyes far away 20s x3; breathe in 4, out 6, x5.
Day 2, 14:00 — Sit tall; squeeze shoulder blades 5s x5; circle wrists x10 each; rest eyes far away 20s x3; breathe in 4, out 6, x5.
Day 3, 11:00 — Stand; calf raises x10; hands clasped behind back, lift gently 10s x3; rest eyes far away 20s x3; breathe in 4, out 6, x5.
Day 4, 15:00 — Chin tucks, hold 5s x5; seated twist 10s each side; rest eyes far away 20s x3; breathe in 4, out 6, x5.
Day 5, 10:30 — Stand; side bends, hold 10s each side; ankle circles x10 each; rest eyes far away 20s x3; breathe in 4, out 6, x5.
Day 6, 13:30 — Sit tall; slow neck rolls x5 each way; spread fingers x10; rest eyes far away 20s x3; breathe in 4, out 6, x5.
Day 7, 16:00 — Full reset: shoulder rolls x10, chin tucks 5s x5, seated twist 10s a side; rest eyes far away 20s x3; breathe in 4, out 6, x8."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = ENTRY.encode("utf-8")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        got = f.read()
    if hashlib.sha256(got).hexdigest() != hashlib.sha256(data).hexdigest():
        print("sha mismatch", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (path, len(data)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
