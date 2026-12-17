import unittest
from laboratorio.app import autenticar, criar_banco


class TestLoginLocal(unittest.TestCase):
    def setUp(self):
        self.banco = criar_banco()

    def tearDown(self):
        self.banco.close()

    def test_credencial_ficticia_valida(self):
        self.assertTrue(autenticar(self.banco, "aluno", "frase-ficticia"))

    def test_senha_errada(self):
        self.assertFalse(autenticar(self.banco, "aluno", "outra"))

    def test_usuario_desconhecido(self):
        self.assertFalse(autenticar(self.banco, "visitante", "frase-ficticia"))

    def test_nome_com_apostrofo(self):
        self.assertFalse(autenticar(self.banco, "D'Ávila", "frase-ficticia"))

    def test_nome_vazio(self):
        self.assertFalse(autenticar(self.banco, "", "frase-ficticia"))

    def test_limite(self):
        self.assertFalse(autenticar(self.banco, "x" * 101, "frase-ficticia"))

    def test_dados_preservados(self):
        autenticar(self.banco, "D'Ávila", "")
        self.assertEqual(self.banco.execute("SELECT COUNT(*) FROM usuarios").fetchone()[0], 1)
