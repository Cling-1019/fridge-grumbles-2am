import os

# The refrigerator complains at 2 AM. One line, at most 139 characters.
LINE = ("2 a.m. again. You opened me four times, took nothing, left the "
        "pickles in charge. I keep your secrets AND leftovers. Shut the door.")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
print(LINE)
