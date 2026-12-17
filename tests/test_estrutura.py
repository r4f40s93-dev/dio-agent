import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


class TestEstrutura(unittest.TestCase):
    def test_skill_registrada(self):
        skill = "skills/vulnerability-analysis/SKILL.md"
        texto = (RAIZ / skill).read_text(encoding="utf-8")
        self.assertTrue(texto.startswith("---\nname: vulnerability-analysis\ndescription:"))
        self.assertIn(skill, (RAIZ / "AGENTS.md").read_text(encoding="utf-8"))

    def test_conhecimento_persona(self):
        a = (RAIZ / "AGENTS.md").read_text(encoding="utf-8")
        self.assertIn("agent/knowledge/security-basics.md", a)
        self.assertIn("Especialização em cibersegurança", (RAIZ / "agent/persona.md").read_text(encoding="utf-8"))

    def test_documentacao(self):
        for caminho in ["skills/vulnerability-analysis/README.md", "agent/knowledge/security-basics.md", "docs/analise-laboratorio.md", "docs/roteiro-validacao-hermes.md"]:
            self.assertTrue((RAIZ / caminho).read_text(encoding="utf-8").strip())
