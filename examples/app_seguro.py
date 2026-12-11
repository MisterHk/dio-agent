"""
app_seguro.py  —  VERSÃO CORRIGIDA do login

Mesma funcionalidade do app_vulneravel.py, mas com a falha de
SQL Injection mitigada: a query agora usa CONSULTA PARAMETRIZADA.

A correção: os valores do usuário não são mais concatenados na query.
Eles viajam separados (como parâmetros), então deixam de ser
interpretados como parte do comando SQL.
"""

import sqlite3


def login(usuario, senha):
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()

    # ✅ SEGURO: a query usa placeholders (?) e os valores vão à parte.
    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))

    resultado = cursor.fetchone()
    conn.close()
    return resultado is not None


if __name__ == "__main__":
    # Agora a tentativa de injeção é tratada como texto comum e falha:
    print(login("admin", "123456"))
    print(login("' OR '1'='1", "qualquer"))  # não burla mais o login
