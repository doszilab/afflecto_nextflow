#!/usr/bin/env python3
"""Emit controlled child outcomes for wrapper regression tests and the CI smoke test."""
from pathlib import Path
import shutil
import sys
import time

case = Path.cwd().name
out = Path("PDBs")
out.mkdir()
source = Path(f"{case}.pdb")
counts = {"zero": 0, "partial": 1, "nonzero_partial": 1, "nonzero_complete": 2,
          "excess": 3, "timeout_zero": 0, "timeout_partial": 1, "invalid": 2}
for index in range(counts.get(case, 2)):
    shutil.copyfile(source, out / f"Conformation{index + 1:07d}.pdb")
if case == "invalid":
    (out / "Conformation0000003.pdb").touch()
    (out / "Conformation0000004.pdb").write_text("ATOM      x invalid coordinates\nTER\n")
    (out / "Conformation0000005.pdb").write_bytes(source.read_bytes().splitlines(True)[0] + b"TER\n")
    (out / "Conformation0000006.pdb").write_bytes(b"".join(
        line for line in source.read_bytes().splitlines(True) if line.startswith(b"ATOM  ")))
    shutil.copyfile(source, out / "Reference_conformation.pdb")
if case == "fatal_stderr":
    print("Segmentation fault", file=sys.stderr)
if case.startswith("timeout"):
    time.sleep(120)
sys.exit(9 if case.startswith("nonzero") else 0)
