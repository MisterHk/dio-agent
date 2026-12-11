"""
app_vulneravel.py  —  EXEMPLO DE LABORATÓRIO (NÃO USAR EM PRODUÇÃO)

Login propositalmente vulnerável a SQL Injection, criado para testar a
skill de análise de vulnerabilidades do DIO Agent.

A falha: a query é montada juntando diretamente o que o usuário digitou,
sem nenhuma validação ou parametrização.
"""

import sqlite3


def login(usuario, senha):
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()

    # ⚠️ VULNERÁVEL: concatena a entrada do usuário direto na query.
    # Um atacante pode digitar  ' OR '1'='1  e burlar o login.
    query = (
        "SELECT * FROM usuarios "
        "WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
    )

    print("Query executada:", query)
    cursor.execute(query)
    resultado = cursor.fetchone()
    conn.close()
    return resultado is not None


if __name__ == "__main__":
    # Exemplo de uso normal e de ataque (apenas em laboratório):
    print(login("admin", "123456"))
    print(login("' OR '1'='1", "qualquer"))  # burla o login
