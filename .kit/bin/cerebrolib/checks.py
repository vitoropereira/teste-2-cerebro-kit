"""As checagens do auditor.

Cada checagem existe porque a podridão correspondente foi encontrada no
pixel-second-brain (cérebro real, em produção). Nenhuma é hipotética.
Ver .kit/DECISOES.md para a evidência de cada uma.

Funções puras sobre o que fs.py descobriu. Nada aqui escreve em disco.
"""

import re
from dataclasses import dataclass

from . import frontmatter, fs

RE_PLACEHOLDER = re.compile(r"\{\{[A-Z0-9_]+\}\}")


@dataclass(frozen=True)
class Problema:
    codigo: str
    caminho: str
    detalhe: str


def _rel(cerebro, caminho):
    return caminho.relative_to(cerebro.raiz).as_posix()


def placeholders(cerebro):
    """{{PLACEHOLDER}} vivo. No cérebro real: 240 deles, em produção."""
    problemas = []
    for arquivo in cerebro.arquivos_md():
        achados = RE_PLACEHOLDER.findall(arquivo.read_text(encoding="utf8"))
        if achados:
            problemas.append(Problema(
                codigo="placeholder",
                caminho=_rel(cerebro, arquivo),
                detalhe="não substituído: " + ", ".join(sorted(set(achados))),
            ))
    return problemas


def pastas_vazias(cerebro):
    """Pasta sem conteúdo, ou só com .gitkeep. No cérebro real: 17 delas."""
    problemas = []
    for pasta in sorted(cerebro.raiz.rglob("*")):
        if not pasta.is_dir():
            continue
        itens = [p for p in pasta.iterdir() if p.name != ".gitkeep"]
        if not itens:
            problemas.append(Problema(
                codigo="pasta-vazia",
                caminho=_rel(cerebro, pasta),
                detalhe="pasta sem conteúdo — estrutura só nasce quando tem o que guardar",
            ))
    return problemas


def skills_duplicadas(cerebro):
    """Mesma skill em dois lugares. No cérebro real: 2 casos."""
    por_nome = {}
    for area in cerebro.containers_de_skills():
        for pasta in area.skills():
            dados, _ = frontmatter.parse((pasta / "SKILL.md").read_text(encoding="utf8"))
            nome = dados.get("name") or pasta.name
            por_nome.setdefault(nome, []).append(_rel(cerebro, pasta))

    problemas = []
    for nome, locais in sorted(por_nome.items()):
        if len(locais) > 1:
            problemas.append(Problema(
                codigo="skill-duplicada",
                caminho=locais[0],
                detalhe=f"skill '{nome}' existe em: " + ", ".join(sorted(locais)),
            ))
    return problemas


def _mtime_mais_novo(pasta, ignorar):
    """mtime do arquivo mais recente sob `pasta`, ignorando `ignorar` e sub-áreas.

    Sub-áreas são auditadas como unidades próprias (areas_recursivas), então o
    conteúdo delas não conta como conteúdo da área-mãe — senão regenerar o MAPA
    de uma sub-área marcaria a mãe como stale em cascata.

    Também ignora _index.md, que é arquivo gerado (não conteúdo do usuário).
    """
    recente = 0.0
    for arquivo in pasta.rglob("*"):
        if not arquivo.is_file() or arquivo == ignorar:
            continue
        if arquivo.name == "_index.md":
            continue
        if "sub-areas" in arquivo.relative_to(pasta).parts:
            continue
        recente = max(recente, arquivo.stat().st_mtime)
    return recente


def mapas_stale(cerebro):
    """MAPA mais velho que o conteúdo. No cérebro real: 32-38 dias de defasagem.

    A regra 'tudo tem mapa' verifica existência, nunca conteúdo — foi por isso
    que o MAPA raiz pôde ser destruído por um robô sem disparar alarme.
    """
    problemas = []
    for area in cerebro.areas_recursivas():
        mapa = area.mapa()
        if mapa is None:
            problemas.append(Problema(
                codigo="mapa-ausente",
                caminho=_rel(cerebro, area.raiz),
                detalhe=f"área '{area.nome}' sem MAPA.md — rode gerar_mapa.py",
            ))
            continue
        if mapa.stat().st_mtime < _mtime_mais_novo(area.raiz, ignorar=mapa):
            problemas.append(Problema(
                codigo="mapa-stale",
                caminho=_rel(cerebro, mapa),
                detalhe="mapa mais velho que o conteúdo da área — rode gerar_mapa.py",
            ))
    return problemas


def skills_orfas(cerebro):
    """Skill em pasta mas fora do índice. No cérebro real: 60% em empresa/."""
    problemas = []
    for area in cerebro.containers_de_skills():
        pastas = area.skills()
        if not pastas:
            continue
        indice = area.indice_skills()
        texto = indice.read_text(encoding="utf8") if indice else ""
        orfas = [p.name for p in pastas if p.name not in texto]
        if orfas:
            problemas.append(Problema(
                codigo="skill-orfa",
                caminho=_rel(cerebro, area.raiz / "skills"),
                detalhe="fora do _index.md: " + ", ".join(sorted(orfas)) + " — rode gerar_index.py",
            ))
    return problemas


def skills_sem_frontmatter(cerebro):
    """SKILL.md sem name/description. No cérebro real: 9 de 50.

    Sem frontmatter, o agente não consegue descobrir a skill.
    """
    problemas = []
    for area in cerebro.containers_de_skills():
        for pasta in area.skills():
            arquivo = pasta / "SKILL.md"
            dados, _ = frontmatter.parse(arquivo.read_text(encoding="utf8"))
            faltando = [c for c in ("name", "description") if not dados.get(c)]
            if faltando:
                problemas.append(Problema(
                    codigo="skill-sem-frontmatter",
                    caminho=_rel(cerebro, arquivo),
                    detalhe="faltando no frontmatter: " + ", ".join(faltando),
                ))
    return problemas


RE_LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
EXTERNOS = ("http://", "https://", "mailto:", "#")

BOTS = ("openclaw", "hermes", "auto-sync", "bot", "[bot]", "jarvis", "root")


def links_quebrados(cerebro):
    """Link markdown relativo apontando pro vazio. No cérebro real: 32."""
    problemas = []
    for arquivo in cerebro.arquivos_md():
        for alvo in RE_LINK.findall(arquivo.read_text(encoding="utf8")):
            partes = alvo.split()
            if not partes:
                continue
            alvo = partes[0].strip()
            if not alvo or alvo.startswith(EXTERNOS):
                continue
            destino = (arquivo.parent / alvo.split("#")[0]).resolve()
            if not destino.exists():
                problemas.append(Problema(
                    codigo="link-quebrado",
                    caminho=_rel(cerebro, arquivo),
                    detalhe=f"aponta pro vazio: {alvo}",
                ))
    return problemas


def capturas_sem_sidecar(cerebro):
    """Captura sem .meta.yaml. É o enforcement que fez o sidecar sobreviver (83%).

    Aceita captura em PASTA: um sidecar na raiz da pasta cobre a pasta inteira.
    Essa é a falha conhecida do modelo original, que só previa arquivo solto.
    """
    problemas = []
    for captura in cerebro.capturas():
        if captura.name == ".meta.yaml":
            continue
        irmao = captura.with_name(captura.name + fs.SIDECAR)
        if irmao.exists():
            continue
        # captura em pasta: um .meta.yaml num diretório ancestral cobre a pasta.
        # Sobe da pasta da captura até inbox/ (inclusive), parando lá.
        coberta = False
        inbox = cerebro.raiz / "inbox"
        for ancestral in captura.parents:
            if (ancestral / ".meta.yaml").exists():
                coberta = True
                break
            if ancestral == inbox:
                break
        if not coberta:
            problemas.append(Problema(
                codigo="sidecar-faltando",
                caminho=_rel(cerebro, captura),
                detalhe="captura sem .meta.yaml — sem sidecar, a consolidação não promove",
            ))
    return problemas


def conceitos_abolidos(cerebro, termos):
    """Canônico citando conceito já abolido. No cérebro real: 'staging' em 20 arquivos."""
    problemas = []
    for arquivo in cerebro.canonicos():
        texto = arquivo.read_text(encoding="utf8").lower()
        achados = [t for t in termos if t.lower() in texto]
        if achados:
            problemas.append(Problema(
                codigo="conceito-abolido",
                caminho=_rel(cerebro, arquivo),
                detalhe="cita conceito abolido: " + ", ".join(achados),
            ))
    return problemas


def robo_em_canonico(commits):
    """Robô escrevendo canônico sem diff review. Foi assim que o MAPA raiz morreu.

    Função pura: recebe os commits como dados. Quem lê o git é o CLI.
    """
    problemas = []
    for commit in commits:
        if commit.get("merge"):
            continue
        autor = commit.get("autor", "").lower()
        if not any(bot in autor for bot in BOTS):
            continue
        canonicos = [
            a for a in commit.get("arquivos", [])
            if a.startswith("cerebro/") and not a.startswith("cerebro/inbox/")
        ]
        if canonicos:
            problemas.append(Problema(
                codigo="robo-sem-review",
                caminho=canonicos[0],
                detalhe=(
                    f"commit {commit['sha']} de '{commit['autor']}' escreveu em canônico "
                    f"sem merge/PR: {', '.join(canonicos)}"
                ),
            ))
    return problemas
