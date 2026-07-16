"""Renderiza MAPA.md e _index.md.

Gerado, nunca escrito à mão — é a única forma de o mapa não apodrecer.
No cérebro real, 38 dos 70 MAPA.md estavam literalmente vazios, e o único
que se manteve vivo era o que uma skill atualizava sozinha.

Só renderiza. Não escreve em disco.
"""

from . import frontmatter

AVISO = "<!-- GERADO por .kit/bin/{script} — não edite à mão. Rode o script. -->"


def _descricao(pasta_skill):
    dados, _ = frontmatter.parse((pasta_skill / "SKILL.md").read_text(encoding="utf8"))
    return dados.get("name", pasta_skill.name), dados.get("description", "—")


def index_skills(area):
    linhas = [
        AVISO.format(script="gerar_index.py"),
        "",
        f"# Skills — {area.nome}",
        "",
    ]
    skills = area.skills()
    if not skills:
        linhas.append("_Nenhuma skill ainda. Skill nasce de execução real — rode `criar-skill`._")
        return "\n".join(linhas) + "\n"

    linhas += ["| Skill | O que faz |", "|---|---|"]
    for pasta in skills:
        nome, desc = _descricao(pasta)
        linhas.append(f"| [`{nome}`]({pasta.name}/SKILL.md) | {desc} |")
    return "\n".join(linhas) + "\n"


def index_rotinas(area):
    linhas = [
        AVISO.format(script="gerar_index.py"),
        "",
        f"# Rotinas — {area.nome}",
        "",
        "> Rotina = **quando**. Skill = **o quê**. Este arquivo é declarativo.",
        "",
    ]
    rotinas = area.rotinas()
    if not rotinas:
        linhas.append("_Nenhuma rotina._")
        return "\n".join(linhas) + "\n"

    linhas += ["| Rotina | Quando | Skill | Status |", "|---|---|---|---|"]
    for arquivo in rotinas:
        dados, _ = frontmatter.parse(arquivo.read_text(encoding="utf8"))
        linhas.append(
            f"| [`{dados.get('nome', arquivo.stem)}`]({arquivo.name}) "
            f"| {dados.get('schedule_legivel', dados.get('schedule', '—'))} "
            f"| {dados.get('skill', '—')} "
            f"| {dados.get('status', '—')} |"
        )
    return "\n".join(linhas) + "\n"


def mapa_area(area):
    linhas = [
        AVISO.format(script="gerar_mapa.py"),
        "",
        f"# MAPA — {area.nome}",
        "",
        "## O que tem aqui",
        "",
    ]
    for pasta in ("contexto", "skills", "rotinas", "sub-areas"):
        if (area.raiz / pasta).is_dir():
            linhas.append(f"- `{pasta}/`")
    linhas.append("")

    skills = area.skills()
    if skills:
        linhas += ["## Skills", ""]
        for p in skills:
            nome, desc = _descricao(p)
            linhas.append(f"- [`{nome}`](skills/{p.name}/SKILL.md) — {desc}")
        linhas.append("")

    subs = area.sub_areas()
    if subs:
        linhas += ["## Sub-áreas", ""]
        for s in subs:
            linhas.append(f"- [`{s.nome}`](sub-areas/{s.nome}/MAPA.md)")
        linhas.append("")

    return "\n".join(linhas).rstrip() + "\n"


def mapa_raiz(cerebro):
    linhas = [
        AVISO.format(script="gerar_mapa.py"),
        "",
        "# MAPA — Cérebro",
        "",
        "## Áreas",
        "",
    ]
    areas = cerebro.areas()
    if not areas:
        linhas.append("_Nenhuma área ainda._")
    for area in areas:
        linhas.append(f"- [`areas/{area.nome}/`](areas/{area.nome}/MAPA.md)")

    if (cerebro.raiz / "empresa").is_dir():
        linhas += ["", "## Contexto geral", "", "- [`empresa/`](empresa/)"]
    if cerebro.tem_inbox():
        linhas += ["", "## Captura", "", "- [`inbox/`](inbox/) — triagem, **não** memória oficial"]

    return "\n".join(linhas).rstrip() + "\n"
