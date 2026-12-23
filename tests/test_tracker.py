import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tracker import adicionar, atualizar_etapa, carregar, prazos_proximos, salvar


class TestTracker(unittest.TestCase):
    def test_adicionar_e_listar(self):
        candidaturas = []
        adicionar(candidaturas, "Empresa Exemplo", "Estágio Dev", prazo="2027-01-25")
        self.assertEqual(len(candidaturas), 1)
        self.assertEqual(candidaturas[0].etapa, "Cadastro")

    def test_prazo_invalido(self):
        with self.assertRaises(ValueError):
            adicionar([], "Empresa", "Vaga", prazo="25/01/2027")

    def test_atualizar_etapa_registra_historico(self):
        candidaturas = []
        adicionar(candidaturas, "Empresa Exemplo", "Estágio Dev")
        atualizar_etapa(candidaturas, 1, "Teste de lógica")
        self.assertEqual(candidaturas[0].etapa, "Teste de lógica")
        self.assertEqual(len(candidaturas[0].historico), 2)

    def test_prazos_proximos(self):
        candidaturas = []
        adicionar(candidaturas, "Perto", "Vaga", prazo="2027-01-20")
        adicionar(candidaturas, "Longe", "Vaga", prazo="2027-03-01")
        adicionar(candidaturas, "Sem prazo", "Vaga")
        resultado = prazos_proximos(candidaturas, dias=7, hoje=date(2027, 1, 15))
        self.assertEqual([c.empresa for c in resultado], ["Perto"])

    def test_salvar_e_carregar(self):
        candidaturas = []
        adicionar(candidaturas, "Empresa Exemplo", "Estágio Dev", prazo="2027-01-25")
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "dados.json"
            salvar(candidaturas, caminho)
            carregadas = carregar(caminho)
        self.assertEqual(carregadas[0].empresa, "Empresa Exemplo")
        self.assertEqual(carregadas[0].prazo, "2027-01-25")


if __name__ == "__main__":
    unittest.main()
