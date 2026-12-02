#!/usr/bin/env python3
"""Ships the fried rice recipe: gate-validate entry.txt, copy to the output dir."""
import json
import os
import pathlib
import sys

GATE_MIN, GATE_MAX = 1, 1000


def load_recipe(root: pathlib.Path) -> str:
    return (root / "entry.txt").read_text(encoding="utf-8")


def gate(text: str) -> list:
    bad = []
    if not text.strip():
        bad.append("recipe text is blank")
    if len(text) > GATE_MAX:
        bad.append(f"{len(text)} chars exceeds the {GATE_MAX} gate")
    return bad


def ship(text: str) -> pathlib.Path:
    target = out_dir()
    target.mkdir(parents=True, exist_ok=True)
    dest = target / "entry.txt"
    dest.write_text(text, encoding="utf-8", newline="\n")
    return dest


def out_dir() -> pathlib.Path:
    return pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent
    recipe = load_recipe(root).rstrip("\n")
    problems = gate(recipe)
    verdict = {"gate": "pass" if not problems else "fail",
               "chars": len(recipe), "problems": problems,
               "dest": str(out_dir() / "entry.txt")}
    print(json.dumps(verdict))
    if problems:
        return 1
    ship(recipe)
    return 0


if __name__ == "__main__":
    sys.exit(main())
