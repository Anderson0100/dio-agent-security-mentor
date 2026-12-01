"""Compara o comportamento observado antes e depois da parametrização."""

import sqlite3
from contextlib import closing

from app import login as fixed_login
from lab.database import create_database
from lab.vulnerable_app import login as vulnerable_login


CASES = (
    ("Credenciais legítimas", "alice", "senha-ficticia-alice"),
    ("Senha incorreta", "alice", "errada"),
    ("SQLi no usuário", "alice' -- ", "errada"),
    ("SQLi na senha", "inexistente", "' OR '1'='1' -- "),
    ("Usuário legítimo com apóstrofo", "d'avila", "senha-ficticia-davila"),
)


def main() -> None:
    print("Comparação local — SQLite em memória — somente contas fictícias")
    print("True = login aceito; False = login recusado")
    for label, username, password in CASES:
        results = []
        for implementation in (vulnerable_login, fixed_login):
            with closing(create_database()) as connection:
                try:
                    results.append(str(implementation(connection, username, password)))
                except sqlite3.Error as error:
                    results.append(type(error).__name__)
        print(f"{label}: vulnerável={results[0]}; parametrizado={results[1]}")


if __name__ == "__main__":
    main()
