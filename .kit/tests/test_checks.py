import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "bin"))

from cerebrolib import checks, fs


def montar(raiz, arquivos, pastas=()):
    for rel, conteudo in arquivos.items():
        alvo = raiz / rel
        alvo.parent.mkdir(parents=True, exist_ok=True)
        alvo.write_text(conteudo, encoding="utf8")
    for rel in pastas:
        (raiz / rel).mkdir(parents=True, exist_ok=True)


class BaseCerebro(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self.tmp.name) / "cerebro"
        self.raiz.mkdir(parents=True)

    def tearDown(self):
        self.tmp.cleanup()

    def cerebro(self):
        return fs.Cerebro(self.raiz)


class TestPlaceholders(BaseCerebro):
    def test_detecta_placeholder(self):
        montar(self.raiz, {"empresa/contexto/geral.md": "Somos a {{EMPRESA_NOME}}."})
        probs = checks.placeholders(self.cerebro())
        self.assertEqual(len(probs), 1)
        self.assertEqual(probs[0].codigo, "placeholder")
        self.assertEqual(probs[0].caminho, "empresa/contexto/geral.md")
        self.assertIn("{{EMPRESA_NOME}}", probs[0].detalhe)

    def test_cerebro_limpo_nao_reclama(self):
        montar(self.raiz, {"empresa/contexto/geral.md": "Somos a BRW."})
        self.assertEqual(checks.placeholders(self.cerebro()), [])


class TestPastasVazias(BaseCerebro):
    def test_detecta_pasta_vazia(self):
        montar(self.raiz, {"empresa/contexto/geral.md": "x"}, pastas=["areas/tech"])
        probs = checks.pastas_vazias(self.cerebro())
        self.assertEqual([p.caminho for p in probs], ["areas/tech"])
        self.assertEqual(probs[0].codigo, "pasta-vazia")

    def test_pasta_so_com_gitkeep_conta_como_vazia(self):
        montar(self.raiz, {"empresa/assets/.gitkeep": ""})
        probs = checks.pastas_vazias(self.cerebro())
        self.assertIn("empresa/assets", [p.caminho for p in probs])

    def test_pasta_com_conteudo_passa(self):
        montar(self.raiz, {"areas/vendas/contexto/geral.md": "x"})
        self.assertEqual(checks.pastas_vazias(self.cerebro()), [])


class TestSkillsDuplicadas(BaseCerebro):
    def test_detecta_mesma_skill_em_dois_lugares(self):
        montar(self.raiz, {
            "areas/vendas/skills/relatorio/SKILL.md": "---\nname: relatorio\n---\n",
            "areas/marketing/skills/relatorio/SKILL.md": "---\nname: relatorio\n---\n",
        })
        probs = checks.skills_duplicadas(self.cerebro())
        self.assertEqual(len(probs), 1)
        self.assertEqual(probs[0].codigo, "skill-duplicada")
        self.assertIn("relatorio", probs[0].detalhe)

    def test_skills_distintas_passam(self):
        montar(self.raiz, {
            "areas/vendas/skills/relatorio/SKILL.md": "---\nname: relatorio\n---\n",
            "areas/marketing/skills/carrossel/SKILL.md": "---\nname: carrossel\n---\n",
        })
        self.assertEqual(checks.skills_duplicadas(self.cerebro()), [])


import os
import time


class TestMapasStale(BaseCerebro):
    def _envelhecer(self, rel, segundos):
        alvo = self.raiz / rel
        antigo = time.time() - segundos
        os.utime(alvo, (antigo, antigo))

    def test_mapa_mais_velho_que_conteudo_falha(self):
        montar(self.raiz, {
            "areas/vendas/MAPA.md": "# vendas",
            "areas/vendas/contexto/geral.md": "novo",
        })
        self._envelhecer("areas/vendas/MAPA.md", 86400)
        probs = checks.mapas_stale(self.cerebro())
        self.assertEqual([p.codigo for p in probs], ["mapa-stale"])
        self.assertEqual(probs[0].caminho, "areas/vendas/MAPA.md")

    def test_mapa_atualizado_passa(self):
        montar(self.raiz, {
            "areas/vendas/contexto/geral.md": "conteudo",
            "areas/vendas/MAPA.md": "# vendas",
        })
        self._envelhecer("areas/vendas/contexto/geral.md", 86400)
        self.assertEqual(checks.mapas_stale(self.cerebro()), [])

    def test_area_sem_mapa_falha(self):
        montar(self.raiz, {"areas/vendas/contexto/geral.md": "x"})
        probs = checks.mapas_stale(self.cerebro())
        self.assertEqual([p.codigo for p in probs], ["mapa-ausente"])

    def test_sub_area_fresca_nao_marca_mae_stale(self):
        montar(self.raiz, {
            "areas/marketing/MAPA.md": "# mkt",
            "areas/marketing/contexto/geral.md": "conteudo",
            "areas/marketing/sub-areas/trafego/MAPA.md": "# trafego",
        })
        # área-mãe inteira envelhecida; sub-área com MAPA fresco (recém-gerado)
        self._envelhecer("areas/marketing/MAPA.md", 3600)
        self._envelhecer("areas/marketing/contexto/geral.md", 7200)
        probs = [p for p in checks.mapas_stale(self.cerebro())
                 if p.caminho == "areas/marketing/MAPA.md"]
        self.assertEqual(probs, [])

    def test_index_regenerado_apos_mapa_nao_marca_stale(self):
        montar(self.raiz, {
            "areas/vendas/MAPA.md": "# vendas",
            "areas/vendas/skills/relatorio/SKILL.md": "---\nname: relatorio\ndescription: x\n---\n",
            "areas/vendas/skills/_index.md": "| relatorio |",
        })
        # MAPA e conteúdo real envelhecidos; o _index.md fica fresco (recém-gerado,
        # como quando gerar_index roda logo após gerar_mapa). Não pode marcar stale.
        self._envelhecer("areas/vendas/MAPA.md", 3600)
        self._envelhecer("areas/vendas/skills/relatorio/SKILL.md", 7200)
        probs = [p for p in checks.mapas_stale(self.cerebro())
                 if p.caminho == "areas/vendas/MAPA.md"]
        self.assertEqual(probs, [])


class TestSkillsOrfas(BaseCerebro):
    def test_skill_fora_do_indice_falha(self):
        montar(self.raiz, {
            "areas/vendas/skills/relatorio/SKILL.md": "---\nname: relatorio\ndescription: x\n---\n",
            "areas/vendas/skills/followup/SKILL.md": "---\nname: followup\ndescription: x\n---\n",
            "areas/vendas/skills/_index.md": "# Skills\n\n- `relatorio` — gera relatório\n",
        })
        probs = checks.skills_orfas(self.cerebro())
        self.assertEqual([p.codigo for p in probs], ["skill-orfa"])
        self.assertIn("followup", probs[0].detalhe)

    def test_skill_no_indice_passa(self):
        montar(self.raiz, {
            "areas/vendas/skills/relatorio/SKILL.md": "---\nname: relatorio\ndescription: x\n---\n",
            "areas/vendas/skills/_index.md": "- `relatorio` — gera relatório\n",
        })
        self.assertEqual(checks.skills_orfas(self.cerebro()), [])

    def test_skills_sem_indice_sao_todas_orfas(self):
        montar(self.raiz, {
            "areas/vendas/skills/relatorio/SKILL.md": "---\nname: relatorio\ndescription: x\n---\n",
        })
        probs = checks.skills_orfas(self.cerebro())
        self.assertEqual(len(probs), 1)
        self.assertIn("relatorio", probs[0].detalhe)


class TestSkillsSemFrontmatter(BaseCerebro):
    def test_skill_sem_frontmatter_falha(self):
        montar(self.raiz, {"areas/vendas/skills/relatorio/SKILL.md": "# Relatório\n\nsem frontmatter"})
        probs = checks.skills_sem_frontmatter(self.cerebro())
        self.assertEqual([p.codigo for p in probs], ["skill-sem-frontmatter"])

    def test_skill_sem_description_falha(self):
        montar(self.raiz, {"areas/vendas/skills/relatorio/SKILL.md": "---\nname: relatorio\n---\n"})
        probs = checks.skills_sem_frontmatter(self.cerebro())
        self.assertEqual(len(probs), 1)
        self.assertIn("description", probs[0].detalhe)

    def test_skill_completa_passa(self):
        montar(self.raiz, {
            "areas/vendas/skills/relatorio/SKILL.md": "---\nname: relatorio\ndescription: gera relatório\n---\n",
        })
        self.assertEqual(checks.skills_sem_frontmatter(self.cerebro()), [])


class TestLinksQuebrados(BaseCerebro):
    def test_link_relativo_inexistente_falha(self):
        montar(self.raiz, {"empresa/MAPA.md": "Ver [contexto](contexto/geral.md)."})
        probs = checks.links_quebrados(self.cerebro())
        self.assertEqual([p.codigo for p in probs], ["link-quebrado"])
        self.assertIn("contexto/geral.md", probs[0].detalhe)

    def test_link_relativo_existente_passa(self):
        montar(self.raiz, {
            "empresa/MAPA.md": "Ver [contexto](contexto/geral.md).",
            "empresa/contexto/geral.md": "x",
        })
        self.assertEqual(checks.links_quebrados(self.cerebro()), [])

    def test_ignora_link_externo_e_ancora(self):
        montar(self.raiz, {"empresa/MAPA.md": "[site](https://x.com) [topo](#topo) [mail](mailto:a@b.c)"})
        self.assertEqual(checks.links_quebrados(self.cerebro()), [])

    def test_link_vazio_nao_quebra_a_auditoria(self):
        montar(self.raiz, {"empresa/MAPA.md": "Um link vazio [x]( ) no meio."})
        # não deve levantar IndexError; alvo vazio é ignorado, não é link quebrado
        probs = checks.links_quebrados(self.cerebro())
        self.assertEqual(probs, [])


class TestCapturasSemSidecar(BaseCerebro):
    def test_captura_sem_sidecar_falha(self):
        montar(self.raiz, {"inbox/vitor/nota.md": "captura"})
        probs = checks.capturas_sem_sidecar(self.cerebro())
        self.assertEqual([p.codigo for p in probs], ["sidecar-faltando"])

    def test_captura_com_sidecar_passa(self):
        montar(self.raiz, {
            "inbox/vitor/nota.md": "captura",
            "inbox/vitor/nota.md.meta.yaml": "autor: vitor\n",
        })
        self.assertEqual(checks.capturas_sem_sidecar(self.cerebro()), [])

    def test_captura_em_pasta_com_sidecar_na_raiz_passa(self):
        """A falha real do modelo do Bruno: só previa arquivo solto."""
        montar(self.raiz, {
            "inbox/vitor/import-docs/.meta.yaml": "autor: vitor\n",
            "inbox/vitor/import-docs/a.md": "x",
            "inbox/vitor/import-docs/b.md": "y",
        })
        self.assertEqual(checks.capturas_sem_sidecar(self.cerebro()), [])

    def test_solo_sem_inbox_passa(self):
        montar(self.raiz, {"empresa/contexto/geral.md": "x"})
        self.assertEqual(checks.capturas_sem_sidecar(self.cerebro()), [])


class TestConceitosAbolidos(BaseCerebro):
    def test_detecta_conceito_abolido(self):
        montar(self.raiz, {"empresa/contexto/fluxo.md": "Trabalhe na branch staging."})
        probs = checks.conceitos_abolidos(self.cerebro(), ["staging"])
        self.assertEqual([p.codigo for p in probs], ["conceito-abolido"])

    def test_sem_conceito_abolido_passa(self):
        montar(self.raiz, {"empresa/contexto/fluxo.md": "Trabalhe na main."})
        self.assertEqual(checks.conceitos_abolidos(self.cerebro(), ["staging"]), [])


class TestRoboEmCanonico(unittest.TestCase):
    def test_robo_escrevendo_canonico_sem_merge_falha(self):
        commits = [{
            "sha": "abc123",
            "autor": "OpenClaw Leonardo",
            "merge": False,
            "arquivos": ["cerebro/MAPA.md"],
        }]
        probs = checks.robo_em_canonico(commits)
        self.assertEqual([p.codigo for p in probs], ["robo-sem-review"])
        self.assertIn("abc123", probs[0].detalhe)

    def test_robo_em_inbox_passa(self):
        commits = [{
            "sha": "abc123",
            "autor": "OpenClaw Leonardo",
            "merge": False,
            "arquivos": ["cerebro/inbox/leo/nota.md"],
        }]
        self.assertEqual(checks.robo_em_canonico(commits), [])

    def test_robo_via_merge_passa(self):
        commits = [{
            "sha": "abc123",
            "autor": "OpenClaw Leonardo",
            "merge": True,
            "arquivos": ["cerebro/MAPA.md"],
        }]
        self.assertEqual(checks.robo_em_canonico(commits), [])

    def test_humano_em_canonico_passa(self):
        commits = [{
            "sha": "abc123",
            "autor": "Vitor",
            "merge": False,
            "arquivos": ["cerebro/MAPA.md"],
        }]
        self.assertEqual(checks.robo_em_canonico(commits), [])


if __name__ == "__main__":
    unittest.main()
