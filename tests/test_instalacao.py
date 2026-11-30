"""Exercita a instalação mínima documentada, fora do checkout."""
import re
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class InstalacaoTest(unittest.TestCase):
    def test_fichas_encontram_todas_as_skills_no_pacote(self):
        with tempfile.TemporaryDirectory() as pasta:
            pacote = Path(pasta)
            for nome in ("agents", "skills"):
                shutil.copytree(ROOT / nome, pacote / nome, ignore=shutil.ignore_patterns("node_modules"))

            destinos = set()
            for ficha in sorted((pacote / "agents").glob("*.md")):
                alvos = re.findall(r"\]\(([^)]+/SKILL\.md)\)", ficha.read_text(encoding="utf-8"))
                self.assertTrue(alvos, f"{ficha.name} não aponta para nenhuma skill")
                for alvo in alvos:
                    caminho = (ficha.parent / alvo).resolve()
                    self.assertTrue(caminho.is_file(), f"{ficha.name} aponta para {alvo}, que não existe")
                    destinos.add(caminho)
            instaladas = {p.resolve() for p in (pacote / "skills").glob("*/SKILL.md")}
            self.assertTrue(instaladas)
            self.assertEqual(destinos, instaladas, "toda skill do pacote é usada por uma ficha")


if __name__ == "__main__":
    unittest.main()
