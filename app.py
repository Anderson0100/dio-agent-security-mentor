"""Login com SQL parametrizado. Exemplo didático, não autenticação de produção."""

import sqlite3
from contextlib import closing

from lab.database import create_database


def login(connection: sqlite3.Connection, username: str, password: str) -> bool:
    # Os valores são enviados separados da estrutura SQL, inclusive as aspas.
    query = "SELECT username FROM users WHERE username = ? AND password = ?"
    return connection.execute(query, (username, password)).fetchone() is not None


def main() -> None:
    with closing(create_database()) as connection:
        print("Laboratório local com dados fictícios; nenhum servidor é iniciado.")
        print("Login legítimo:", login(connection, "alice", "senha-ficticia-alice"))
        print("Senha incorreta:", login(connection, "alice", "errada"))
        print("Tentativa de SQLi:", login(connection, "alice' -- ", "errada"))


if __name__ == "__main__":
    main()
