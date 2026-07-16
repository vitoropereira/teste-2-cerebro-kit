import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "bin"))

from cerebrolib import frontmatter


class TestFrontmatter(unittest.TestCase):
    def test_sem_frontmatter_devolve_dict_vazio(self):
        dados, corpo = frontmatter.parse("# Só um título\n\ntexto")
        self.assertEqual(dados, {})
        self.assertEqual(corpo, "# Só um título\n\ntexto")

    def test_chave_valor_simples(self):
        texto = "---\nname: relatorio-vendas\narea: vendas\n---\n# Corpo"
        dados, corpo = frontmatter.parse(texto)
        self.assertEqual(dados["name"], "relatorio-vendas")
        self.assertEqual(dados["area"], "vendas")
        self.assertEqual(corpo, "# Corpo")

    def test_lista_inline(self):
        dados, _ = frontmatter.parse("---\ntags: [ia, vendas, cron]\n---\n")
        self.assertEqual(dados["tags"], ["ia", "vendas", "cron"])

    def test_lista_inline_vazia(self):
        dados, _ = frontmatter.parse("---\nrelacionado: []\n---\n")
        self.assertEqual(dados["relacionado"], [])

    def test_lista_com_hifen(self):
        texto = "---\ntags:\n  - ia\n  - vendas\n---\n"
        dados, _ = frontmatter.parse(texto)
        self.assertEqual(dados["tags"], ["ia", "vendas"])

    def test_bloco_folded(self):
        texto = "---\ndescription: >\n  Lê a planilha\n  e gera relatório.\nname: x\n---\n"
        dados, _ = frontmatter.parse(texto)
        self.assertEqual(dados["description"], "Lê a planilha e gera relatório.")
        self.assertEqual(dados["name"], "x")

    def test_bloco_literal(self):
        texto = "---\nnota: |\n  linha1\n  linha2\n---\n"
        dados, _ = frontmatter.parse(texto)
        self.assertEqual(dados["nota"], "linha1\nlinha2")

    def test_remove_aspas(self):
        dados, _ = frontmatter.parse('---\nschedule: "0 5 * * *"\n---\n')
        self.assertEqual(dados["schedule"], "0 5 * * *")

    def test_ignora_comentario(self):
        dados, _ = frontmatter.parse("---\n# comentário\nname: x\n---\n")
        self.assertEqual(dados, {"name": "x"})

    def test_delimitador_sem_fechamento_nao_e_frontmatter(self):
        dados, corpo = frontmatter.parse("---\nname: x\nsem fim")
        self.assertEqual(dados, {})
        self.assertEqual(corpo, "---\nname: x\nsem fim")


if __name__ == "__main__":
    unittest.main()
