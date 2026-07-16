#!/usr/bin/env python3
"""O auditor. Falha (exit 1) se o cérebro está apodrecendo.

Cada checagem existe porque a podridão correspondente foi encontrada no
cérebro real da Pixel. Ver .kit/DECISOES.md.
"""

import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from cerebrolib import checks, fs

# Conceitos abolidos que não podem sobreviver no canônico. Esta é a infra do
# check — o kit genérico não impõe NENHUM termo abolido de fábrica: "staging"
# era específico da Pixel, e um cliente genérico pode ter "staging" no próprio
# vocabulário (deploy, pipeline, site) sem que isso seja podridão. Cada cliente
# configura aqui os SEUS próprios conceitos abolidos, se e quando tiver algum.
CONCEITOS_ABOLIDOS = []

MAX_COMMITS = 200


def _commits_do_git(limite=MAX_COMMITS):
    """Lê o git log. Devolve [] se não estiver num repo git."""
    try:
        bruto = subprocess.run(
            ["git", "log", f"-{limite}", "--format=%x00%H%x1f%an%x1f%p", "--name-only"],
            capture_output=True, text=True, check=True,
        ).stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None

    commits = []
    for bloco in bruto.split("\x00"):
        if not bloco.strip():
            continue
        cabecalho, _, corpo = bloco.partition("\n")
        partes = cabecalho.split("\x1f")
        if len(partes) < 3:
            continue
        sha, autor, pais = partes[0], partes[1], partes[2]
        commits.append({
            "sha": sha[:7],
            "autor": autor,
            "merge": len(pais.split()) > 1,
            "arquivos": [l.strip() for l in corpo.splitlines() if l.strip()],
        })
    return commits


def main():
    p = argparse.ArgumentParser(description="Audita a saúde do cérebro.")
    p.add_argument("--raiz", default="cerebro", help="raiz do cérebro (default: cerebro)")
    p.add_argument("--sem-git", action="store_true", help="pula a checagem de robô em canônico")
    args = p.parse_args()

    cerebro = fs.Cerebro(Path(args.raiz))
    if not cerebro.existe():
        print(f"Cérebro ainda não inicializado em '{args.raiz}'.")
        print("Abra este repo no seu agente e diga: começar")
        return 0

    problemas = []
    problemas += checks.placeholders(cerebro)
    problemas += checks.pastas_vazias(cerebro)
    problemas += checks.skills_duplicadas(cerebro)
    problemas += checks.mapas_stale(cerebro)
    problemas += checks.skills_orfas(cerebro)
    problemas += checks.skills_sem_frontmatter(cerebro)
    problemas += checks.links_quebrados(cerebro)
    problemas += checks.capturas_sem_sidecar(cerebro)
    problemas += checks.conceitos_abolidos(cerebro, CONCEITOS_ABOLIDOS)

    if args.sem_git:
        print("· checagem de robô em canônico: pulada (--sem-git)\n")
    else:
        commits = _commits_do_git()
        if commits is None:
            print("· checagem de robô em canônico: pulada (não é um repo git)\n")
        else:
            problemas += checks.robo_em_canonico(commits)

    if not problemas:
        print("✓ Cérebro saudável. Nenhum problema encontrado.")
        return 0

    por_codigo = {}
    for prob in problemas:
        por_codigo.setdefault(prob.codigo, []).append(prob)

    print(f"✗ {len(problemas)} problema(s) encontrado(s):\n")
    for codigo in sorted(por_codigo):
        print(f"  [{codigo}]")
        for prob in por_codigo[codigo]:
            print(f"    {prob.caminho}")
            print(f"      → {prob.detalhe}")
        print()
    return 1


if __name__ == "__main__":
    sys.exit(main())
