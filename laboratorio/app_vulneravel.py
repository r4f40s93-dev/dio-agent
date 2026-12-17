"""Amostra para análise estática: SQL construído por concatenação.
Não executa SQL, não autentica ninguém e não acessa rede ou arquivos.
"""


def ilustrar_consulta(nome: str, senha: str) -> str:
    """Exemplo deliberadamente incorreto: nunca envie a um banco."""
    return "SELECT nome FROM usuarios WHERE nome = '" + nome + "' AND senha = '" + senha + "'"
