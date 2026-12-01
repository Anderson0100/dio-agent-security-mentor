"""Versão inicial vulnerável do login. Apenas para o laboratório em memória."""

import sqlite3


def login(connection: sqlite3.Connection, username: str, password: str) -> bool:
    # Vulnerabilidade intencional: a entrada altera a estrutura do SQL.
    query = (
        "SELECT username FROM users WHERE username = '"
        + username
        + "' AND password = '"
        + password
        + "'"
    )
    return connection.execute(query).fetchone() is not None
