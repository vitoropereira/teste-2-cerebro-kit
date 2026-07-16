"""Descoberta da estrutura do cérebro.

Só descobre. Não julga nada — julgar é papel de checks.py.
"""

from pathlib import Path

SIDECAR = ".meta.yaml"
PRIVADO = "privado"


class Area:
    def __init__(self, raiz):
        self.raiz = Path(raiz)

    @property
    def nome(self):
        return self.raiz.name

    def mapa(self):
        alvo = self.raiz / "MAPA.md"
        return alvo if alvo.exists() else None

    def _pasta_skills(self):
        return self.raiz / "skills"

    def skills(self):
        """Pastas de skill — uma pasta é skill se contém SKILL.md."""
        pasta = self._pasta_skills()
        if not pasta.is_dir():
            return []
        return sorted(
            (p for p in pasta.iterdir() if p.is_dir() and (p / "SKILL.md").exists()),
            key=lambda p: p.name,
        )

    def indice_skills(self):
        alvo = self._pasta_skills() / "_index.md"
        return alvo if alvo.exists() else None

    def rotinas(self):
        pasta = self.raiz / "rotinas"
        if not pasta.is_dir():
            return []
        return sorted(p for p in pasta.glob("*.md") if p.name != "_index.md")

    def sub_areas(self):
        pasta = self.raiz / "sub-areas"
        if not pasta.is_dir():
            return []
        return [Area(p) for p in sorted(pasta.iterdir()) if p.is_dir()]

    def __repr__(self):
        return f"Area({self.nome})"


class Cerebro:
    def __init__(self, raiz):
        self.raiz = Path(raiz)

    def existe(self):
        return self.raiz.is_dir()

    def areas(self):
        pasta = self.raiz / "areas"
        if not pasta.is_dir():
            return []
        return [Area(p) for p in sorted(pasta.iterdir()) if p.is_dir()]

    def areas_recursivas(self):
        """Todas as áreas, incluindo sub-áreas em qualquer profundidade."""
        saida = []
        fila = list(self.areas())
        while fila:
            area = fila.pop(0)
            saida.append(area)
            fila.extend(area.sub_areas())
        return saida

    def containers_de_skills(self):
        """Áreas (recursivas) + empresa/ se tiver skills/.

        empresa/skills/ guarda skills cross-área — o engine precisa enxergá-la
        para indexar e auditar (senão vira skill órfã, o buraco da DECISÃO #4).
        """
        conts = self.areas_recursivas()
        empresa = Area(self.raiz / "empresa")
        if (empresa.raiz / "skills").is_dir():
            conts = conts + [empresa]
        return conts

    def _pasta_inbox(self):
        return self.raiz / "inbox"

    def tem_inbox(self):
        return self._pasta_inbox().is_dir()

    def capturas(self):
        """Arquivos de captura: não-sidecar, fora de privado/."""
        if not self.tem_inbox():
            return []
        saida = []
        for p in sorted(self._pasta_inbox().rglob("*")):
            if not p.is_file():
                continue
            if p.name.endswith(SIDECAR):
                continue
            if PRIVADO in p.relative_to(self._pasta_inbox()).parts:
                continue
            saida.append(p)
        return saida

    def arquivos_md(self):
        if not self.existe():
            return []
        return sorted(self.raiz.rglob("*.md"))

    def canonicos(self):
        """Markdown canônico: tudo sob cerebro/ exceto inbox/."""
        inbox = self._pasta_inbox()
        return [p for p in self.arquivos_md() if inbox not in p.parents]
