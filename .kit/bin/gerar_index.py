#!/usr/bin/env python3
"""Regenera skills/_index.md e rotinas/_index.md de cada área. Idempotente."""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from cerebrolib import fs, render


def main():
    p = argparse.ArgumentParser(description="Regenera os _index.md do cérebro.")
    p.add_argument("--raiz", default="cerebro", help="raiz do cérebro (default: cerebro)")
    args = p.parse_args()

    cerebro = fs.Cerebro(Path(args.raiz))
    if not cerebro.existe():
        print(f"Cérebro não encontrado em '{args.raiz}'. Rode o onboarding: diga 'começar'.")
        return 0

    escritos = []
    for area in cerebro.containers_de_skills():
        if area.skills():
            alvo = area.raiz / "skills" / "_index.md"
            alvo.write_text(render.index_skills(area), encoding="utf8")
            escritos.append(alvo)
    for area in cerebro.areas_recursivas():
        if area.rotinas():
            alvo = area.raiz / "rotinas" / "_index.md"
            alvo.write_text(render.index_rotinas(area), encoding="utf8")
            escritos.append(alvo)

    for a in escritos:
        print(f"✓ {a}")
    print(f"\n{len(escritos)} índice(s) regenerado(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
