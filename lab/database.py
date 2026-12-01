"""SQLite descartável com contas fictícias. Não usar como autenticação real."""

import sqlite3


def create_database() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.execute(
        "CREATE TABLE users (username TEXT PRIMARY KEY, password TEXT NOT NULL)"
    )
    # Texto puro é uma simplificação explícita para isolar o estudo de SQLi.
    # Uma aplicação real precisa de armazenamento e verificação segura de senhas.
    connection.executemany(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        [
            ("alice", "senha-ficticia-alice"),
            ("d'avila", "senha-ficticia-davila"),
            ("joão", "senha-ficticia-joao"),
        ],
    )
    connection.commit()
    return connection
