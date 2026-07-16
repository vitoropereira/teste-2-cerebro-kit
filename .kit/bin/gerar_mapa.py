#!/usr/bin/env python3
"""Regenera MAPA.md da raiz e de cada área. Idempotente."""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from cerebrolib import fs, render


def main():
    p = argparse.ArgumentParser(description="Regenera os MAPA.md do cérebro.")
    p.add_argument("--raiz", default="cerebro", help="raiz do cérebro (default: cerebro)")
    args = p.parse_args()

    cerebro = fs.Cerebro(Path(args.raiz))
    if not cerebro.existe():
        print(f"Cérebro não encontrado em '{args.raiz}'. Rode o onboarding: diga 'começar'.")
        return 0

    escritos = []
    alvo = cerebro.raiz / "MAPA.md"
    alvo.write_text(render.mapa_raiz(cerebro), encoding="utf8")
    escritos.append(alvo)

    for area in cerebro.areas_recursivas():
        alvo = area.raiz / "MAPA.md"
        alvo.write_text(render.mapa_area(area), encoding="utf8")
        escritos.append(alvo)

    for a in escritos:
        print(f"✓ {a}")
    print(f"\n{len(escritos)} mapa(s) regenerado(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
