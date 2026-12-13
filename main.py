# The fridge light saw everything at 3 a.m.
entry = (
    "Third night I've watched him hack his sister's birthday cake, "
    "mumbling \"it's losing moisture\"; at breakfast he'll blame "
    "Grandma \u2014 Grandma moved out in March."
)

assert len(entry) <= 200, len(entry)
import os
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry + "\n")
print(entry)
