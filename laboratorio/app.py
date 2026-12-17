"""Login didático local, em memória, sem serviço de rede nem dados reais."""

import hashlib
import hmac
import sqlite3

SALT_DEMO = b"sal-ficticio-exclusivo-laboratorio"
ITERACOES = 600_000


def derivar(senha: str) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), SALT_DEMO, ITERACOES)


def criar_banco() -> sqlite3.Connection:
    banco = sqlite3.connect(":memory:")
    banco.execute("CREATE TABLE usuarios (nome TEXT PRIMARY KEY, resumo BLOB NOT NULL)")
    banco.execute("INSERT INTO usuarios VALUES (?, ?)", ("aluno", derivar("frase-ficticia")))
    return banco


def autenticar(banco: sqlite3.Connection, nome: str, senha: str) -> bool:
    if not nome or len(nome) > 100 or len(senha) > 200:
        return False
    registro = banco.execute("SELECT resumo FROM usuarios WHERE nome = ?", (nome,)).fetchone()
    if registro is None:
        return False
    return hmac.compare_digest(registro[0], derivar(senha))


def main():
    banco = criar_banco()
    try:
        print("Laboratório: acesso fictício válido:", autenticar(banco, "aluno", "frase-ficticia"))
        print("Laboratório: nome desconhecido:", autenticar(banco, "visitante", "frase-ficticia"))
    finally:
        banco.close()


if __name__ == "__main__":
    main()
