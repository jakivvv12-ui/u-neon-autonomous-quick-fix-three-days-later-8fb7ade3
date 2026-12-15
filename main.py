import os

TEXT = (
    "Quick fix deployed: I rewrote the module, the service that calls "
    "it, and the tests that believed in it. Three days. Morale remains "
    "excellent."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
