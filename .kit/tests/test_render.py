import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "bin"))

from cerebrolib import fs, render


def montar(raiz, arquivos):
    for rel, conteudo in arquivos.items():
        alvo = raiz / rel
        alvo.parent.mkdir(parents=True, exist_ok=True)
        alvo.write_text(conteudo, encoding="utf8")


class TestRender(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self.tmp.name) / "cerebro"
        self.raiz.mkdir(parents=True)

    def tearDown(self):
        self.tmp.cleanup()

    def test_index_skills_lista_todas_com_description(self):
        montar(self.raiz, {
            "areas/vendas/skills/relatorio/SKILL.md":
                "---\nname: relatorio\ndescription: Gera o relatório diário.\n---\n",
            "areas/vendas/skills/followup/SKILL.md":
                "---\nname: followup\ndescription: Cobra leads frios.\n---\n",
        })
        area = fs.Cerebro(self.raiz).areas()[0]
        saida = render.index_skills(area)
        self.assertIn("GERADO", saida)
        self.assertIn("`followup`", saida)
        self.assertIn("Cobra leads frios.", saida)
        self.assertIn("`relatorio`", saida)
        self.assertIn("Gera o relatório diário.", saida)

    def test_index_skills_ordena_alfabeticamente(self):
        montar(self.raiz, {
            "areas/vendas/skills/zeta/SKILL.md": "---\nname: zeta\ndescription: z\n---\n",
            "areas/vendas/skills/alfa/SKILL.md": "---\nname: alfa\ndescription: a\n---\n",
        })
        area = fs.Cerebro(self.raiz).areas()[0]
        saida = render.index_skills(area)
        self.assertLess(saida.index("`alfa`"), saida.index("`zeta`"))

    def test_index_rotinas_mostra_schedule_e_skill(self):
        montar(self.raiz, {
            "areas/vendas/rotinas/relatorio-diario.md":
                '---\nnome: relatorio-diario\nschedule: "0 8 * * *"\n'
                'schedule_legivel: "Diária 08:00 BRT"\nskill: areas/vendas/skills/relatorio/SKILL.md\n'
                'status: ativo\n---\n',
        })
        area = fs.Cerebro(self.raiz).areas()[0]
        saida = render.index_rotinas(area)
        self.assertIn("relatorio-diario", saida)
        self.assertIn("Diária 08:00 BRT", saida)
        self.assertIn("ativo", saida)

    def test_mapa_area_lista_pastas_e_skills(self):
        montar(self.raiz, {
            "areas/vendas/contexto/geral.md": "x",
            "areas/vendas/skills/relatorio/SKILL.md": "---\nname: relatorio\ndescription: d\n---\n",
        })
        area = fs.Cerebro(self.raiz).areas()[0]
        saida = render.mapa_area(area)
        self.assertIn("GERADO", saida)
        self.assertIn("vendas", saida)
        self.assertIn("contexto/", saida)
        self.assertIn("relatorio", saida)

    def test_mapa_raiz_lista_areas(self):
        montar(self.raiz, {
            "areas/vendas/MAPA.md": "# v",
            "areas/marketing/MAPA.md": "# m",
        })
        saida = render.mapa_raiz(fs.Cerebro(self.raiz))
        self.assertIn("GERADO", saida)
        self.assertIn("areas/marketing/", saida)
        self.assertIn("areas/vendas/", saida)


if __name__ == "__main__":
    unittest.main()
