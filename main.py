import os

# One-line printer apology: exactly one line, 1-120 chars, no trailing
# newline. Written verbatim; the gate counts characters, not bytes.
ENTRY = "Sorry I jammed. You fed me the cheapest paper in the building, then acted surprised when I choked on it."

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
