"""Offline regression check. Run from this project directory."""
import json, subprocess, sys
from pathlib import Path
import run


def data(name):
    return json.loads(Path(name).read_text())


from contextlib import redirect_stdout
from io import StringIO
rows = data("scores.json")["cases"]
assert len(rows) == 10
out = StringIO()
with redirect_stdout(out):
    run.decide(rows, [row["risk"] for row in rows], 8)
print(out.getvalue())
assert "expected hours covered 9.9" in out.getvalue()
print("Regression check passed")
