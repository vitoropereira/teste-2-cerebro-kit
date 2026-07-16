import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "bin"))

from cerebrolib import fs


def montar(raiz, arquivos):
    """arquivos: dict {caminho relativo: conteúdo}"""
    for rel, conteudo in arquivos.items():
        alvo = raiz / rel
        alvo.parent.mkdir(parents=True, exist_ok=True)
        alvo.write_text(conteudo, encoding="utf8")


class TestCerebro(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self.tmp.name) / "cerebro"

    def tearDown(self):
        self.tmp.cleanup()

    def test_cerebro_inexistente(self):
        self.assertFalse(fs.Cerebro(self.raiz).existe())

    def test_descobre_areas(self):
        montar(self.raiz, {
            "MAPA.md": "# raiz",
            "areas/vendas/MAPA.md": "# vendas",
            "areas/marketing/MAPA.md": "# marketing",
        })
        c = fs.Cerebro(self.raiz)
        self.assertTrue(c.existe())
        self.assertEqual(sorted(a.nome for a in c.areas()), ["marketing", "vendas"])

    def test_descobre_skills_como_pastas(self):
        montar(self.raiz, {
            "areas/vendas/skills/relatorio/SKILL.md": "---\nname: relatorio\n---\n",
            "areas/vendas/skills/followup/SKILL.md": "---\nname: followup\n---\n",
            "areas/vendas/skills/_index.md": "# índice",
        })
        area = fs.Cerebro(self.raiz).areas()[0]
        self.assertEqual(sorted(s.name for s in area.skills()), ["followup", "relatorio"])
        self.assertEqual(area.indice_skills().name, "_index.md")

    def test_pasta_sem_skill_md_nao_e_skill(self):
        montar(self.raiz, {
            "areas/vendas/skills/relatorio/SKILL.md": "---\nname: relatorio\n---\n",
            "areas/vendas/skills/_templates/nota.md": "rascunho",
        })
        area = fs.Cerebro(self.raiz).areas()[0]
        self.assertEqual([s.name for s in area.skills()], ["relatorio"])

    def test_sub_areas_recursivas(self):
        montar(self.raiz, {
            "areas/marketing/MAPA.md": "# mkt",
            "areas/marketing/sub-areas/trafego/MAPA.md": "# trafego",
        })
        area = fs.Cerebro(self.raiz).areas()[0]
        self.assertEqual([s.nome for s in area.sub_areas()], ["trafego"])

    def test_areas_recursivas_multinivel(self):
        montar(self.raiz, {
            "MAPA.md": "# raiz",
            "areas/marketing/MAPA.md": "# marketing",
            "areas/marketing/sub-areas/trafego/MAPA.md": "# trafego",
            "areas/marketing/sub-areas/trafego/sub-areas/ads/MAPA.md": "# ads",
        })
        c = fs.Cerebro(self.raiz)
        nomes = sorted(a.nome for a in c.areas_recursivas())
        self.assertEqual(nomes, ["ads", "marketing", "trafego"])

    def test_capturas_ignoram_sidecar_e_privado(self):
        montar(self.raiz, {
            "inbox/vitor/nota.md": "captura",
            "inbox/vitor/nota.md.meta.yaml": "autor: vitor",
            "inbox/vitor/privado/segredo.md": "não sobe",
        })
        c = fs.Cerebro(self.raiz)
        self.assertTrue(c.tem_inbox())
        self.assertEqual([p.name for p in c.capturas()], ["nota.md"])

    def test_canonicos_excluem_inbox(self):
        montar(self.raiz, {
            "empresa/contexto/geral.md": "canônico",
            "inbox/vitor/nota.md": "captura",
        })
        nomes = [p.name for p in fs.Cerebro(self.raiz).canonicos()]
        self.assertEqual(nomes, ["geral.md"])

    def test_sem_inbox_quando_solo(self):
        montar(self.raiz, {"empresa/contexto/geral.md": "x"})
        self.assertFalse(fs.Cerebro(self.raiz).tem_inbox())


if __name__ == "__main__":
    unittest.main()
