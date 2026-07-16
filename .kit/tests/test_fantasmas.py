"""Invariantes que TODO cérebro gerado tem que cumprir.

Sem update path, a validação é a única rede. Estes testes rodam contra um cérebro
gerado (real ou simulado) e checam o que não pode variar entre clientes.
"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ_KIT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ_KIT / ".kit" / "bin"))

from cerebrolib import checks, fs


def montar(raiz, arquivos):
    for rel, conteudo in arquivos.items():
        alvo = raiz / rel
        alvo.parent.mkdir(parents=True, exist_ok=True)
        alvo.write_text(conteudo, encoding="utf8")


SKILL_OK = "---\nname: {nome}\ndescription: Faz {nome}.\n---\n\n# {nome}\n"


class TestInvariantesUniversais(unittest.TestCase):
    """Valem pra QUALQUER cérebro gerado, independente do perfil."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.raiz = Path(self.tmp.name) / "cerebro"
        self.raiz.mkdir(parents=True)

    def tearDown(self):
        self.tmp.cleanup()

    def _auditar_tudo(self):
        c = fs.Cerebro(self.raiz)
        return (
            checks.placeholders(c)
            + checks.pastas_vazias(c)
            + checks.skills_duplicadas(c)
            + checks.mapas_stale(c)
            + checks.skills_orfas(c)
            + checks.skills_sem_frontmatter(c)
            + checks.links_quebrados(c)
            + checks.capturas_sem_sidecar(c)
            + checks.conceitos_abolidos(c, ["staging"])
        )

    def test_cerebro_solo_bem_formado_passa(self):
        # Conteúdo primeiro, MAPA.md por último em cada nível — como no onboarding
        # real (gerar_mapa.py só roda depois que o conteúdo existe). Gerar o MAPA
        # antes do conteúdo da área faria mapas_stale() acusar (corretamente) que o
        # mapa é mais velho que o que ele deveria descrever.
        montar(self.raiz, {
            "empresa/contexto/geral.md": "Consultório de nutrição esportiva.\n",
            "areas/atendimento/contexto/geral.md": "12 pacientes/semana.\n",
            "areas/atendimento/skills/planilha-retorno/SKILL.md": SKILL_OK.format(nome="planilha-retorno"),
            "areas/atendimento/skills/_index.md": "| [`planilha-retorno`](planilha-retorno/SKILL.md) | x |\n",
            "areas/atendimento/MAPA.md": "# MAPA — atendimento\n",
            "MAPA.md": "# MAPA\n\n- [`areas/atendimento/`](areas/atendimento/MAPA.md)\n",
        })
        self.assertEqual(self._auditar_tudo(), [])

    def test_solo_nao_tem_inbox(self):
        montar(self.raiz, {"empresa/contexto/geral.md": "x"})
        self.assertFalse(fs.Cerebro(self.raiz).tem_inbox())

    def test_nenhuma_pasta_vazia_sobrevive(self):
        montar(self.raiz, {"empresa/contexto/geral.md": "x"})
        (self.raiz / "areas" / "financeiro").mkdir(parents=True)
        probs = checks.pastas_vazias(fs.Cerebro(self.raiz))
        self.assertTrue(probs, "área sem conteúdo tem que falhar a auditoria")

    def test_nenhum_placeholder_sobrevive(self):
        montar(self.raiz, {"empresa/contexto/geral.md": "Somos a {{EMPRESA_NOME}}."})
        self.assertTrue(checks.placeholders(fs.Cerebro(self.raiz)))

    def test_skill_gerada_sem_indice_e_orfa(self):
        montar(self.raiz, {
            "areas/vendas/skills/relatorio/SKILL.md": SKILL_OK.format(nome="relatorio"),
        })
        self.assertTrue(checks.skills_orfas(fs.Cerebro(self.raiz)))

    def test_empresa_skills_sao_vistas_pelo_engine(self):
        # skill cross-área em empresa/skills/ NÃO pode ser ponto cego (DECISÃO #4).
        # Sem índice, o engine tem que enxergá-la como órfã — prova que a vê.
        montar(self.raiz, {
            "empresa/skills/gerar-assinatura/SKILL.md":
                "---\nname: gerar-assinatura\ndescription: Gera assinatura.\n---\n",
        })
        orfas = checks.skills_orfas(fs.Cerebro(self.raiz))
        self.assertTrue(
            any("gerar-assinatura" in p.detalhe for p in orfas),
            "empresa/skills/ deve ser vista pelas checagens de skill",
        )


ONBOARDED = (RAIZ_KIT / "cerebro").exists()


class TestKitIntegro(unittest.TestCase):
    """O kit entregue não pode estar sujo.

    Invariantes de TEMPLATE: valem antes do onboarding. Depois que o cérebro
    nasce, cerebro/ e .claude/commands/ são legítimos (Fase 2.7 commita o
    cérebro; o adaptador instala os commands) — então estes testes se
    desligam, senão o CI do cliente nasce vermelho no primeiro push.
    A pureza do template na ENTREGA é garantida pelo gate do empacotar.sh.
    """

    @unittest.skipIf(ONBOARDED, "cérebro já gerado — invariante de template não se aplica")
    def test_template_nao_contem_cerebro(self):
        self.assertFalse(
            (RAIZ_KIT / "cerebro").exists(),
            "o template NÃO pode conter cerebro/ — ele nasce do onboarding",
        )

    @unittest.skipIf(ONBOARDED, "cérebro já gerado — invariante de template não se aplica")
    def test_template_nao_contem_claude_commands(self):
        # .claude/commands/ é o que o adaptador instala — é isso que não pode
        # vir de fábrica. .claude/settings.local.json é artefato local do
        # harness (git-ignorado, fora do zip) e não conta como sujeira.
        self.assertFalse(
            (RAIZ_KIT / ".claude" / "commands").exists(),
            "o template NÃO pode conter .claude/commands/ — adaptadores instalam commands no onboarding",
        )

    def test_auditor_nao_quebra_sem_cerebro(self):
        r = subprocess.run(
            [sys.executable, str(RAIZ_KIT / ".kit/bin/auditar.py"), "--raiz", "/tmp/nao-existe-xyz"],
            capture_output=True, text=True,
        )
        self.assertEqual(r.returncode, 0)
        self.assertIn("começar", r.stdout)

    def test_meta_skills_tem_frontmatter(self):
        from cerebrolib import frontmatter
        skills = sorted((RAIZ_KIT / ".kit/skills").glob("*/SKILL.md"))
        self.assertGreaterEqual(len(skills), 4)
        for skill in skills:
            dados, _ = frontmatter.parse(skill.read_text(encoding="utf8"))
            self.assertTrue(dados.get("name"), f"{skill}: sem name")
            self.assertTrue(dados.get("description"), f"{skill}: sem description")


if __name__ == "__main__":
    unittest.main()
