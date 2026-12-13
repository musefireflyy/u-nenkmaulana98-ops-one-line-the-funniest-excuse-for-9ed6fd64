import os

line = (
    "Sorry I'm late — I left on time, but my GPS rerouted me past "
    "my ex's street, so I drove by very slowly. Three times. "
    "She wasn't even home."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line + "\n")
