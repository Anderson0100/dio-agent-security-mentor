"""Regressões de comportamento contra um banco real, isolado em memória."""

import sqlite3
import unittest

from app import login
from lab.database import create_database
from lab.vulnerable_app import login as vulnerable_login


class LoginTests(unittest.TestCase):
    def setUp(self):
        self.connection = create_database()
        self.addCleanup(self.connection.close)

    def test_valid_credentials_work_before_and_after(self):
        for implementation in (vulnerable_login, login):
            with self.subTest(implementation=implementation.__module__):
                self.assertTrue(implementation(self.connection, "alice", "senha-ficticia-alice"))

    def test_wrong_password_is_rejected(self):
        self.assertFalse(login(self.connection, "alice", "errada"))

    def test_unknown_user_is_rejected(self):
        self.assertFalse(login(self.connection, "inexistente", "senha-ficticia-alice"))

    def test_empty_credentials_are_rejected(self):
        self.assertFalse(login(self.connection, "", ""))

    def test_username_bypass_is_reproduced_and_blocked(self):
        username = "alice' -- "
        self.assertTrue(vulnerable_login(self.connection, username, "errada"))
        self.assertFalse(login(self.connection, username, "errada"))

    def test_password_bypass_is_reproduced_and_blocked(self):
        password = "' OR '1'='1' -- "
        self.assertTrue(vulnerable_login(self.connection, "inexistente", password))
        self.assertFalse(login(self.connection, "inexistente", password))

    def test_apostrophe_in_legitimate_username(self):
        with self.assertRaises(sqlite3.OperationalError):
            vulnerable_login(self.connection, "d'avila", "senha-ficticia-davila")
        self.assertTrue(login(self.connection, "d'avila", "senha-ficticia-davila"))

    def test_unicode_username_remains_valid(self):
        self.assertTrue(login(self.connection, "joão", "senha-ficticia-joao"))

    def test_sql_like_text_is_valid_literal_data(self):
        username, password = "' OR 1=1 -- ", "' OR 'x'='x"
        self.connection.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, password),
        )
        self.assertTrue(login(self.connection, username, password))
        self.assertFalse(login(self.connection, username, "errada"))

    def test_statement_like_input_does_not_change_database(self):
        # Executado somente na versão parametrizada e no banco descartável.
        self.assertFalse(login(self.connection, "'; DROP TABLE users; -- ", "errada"))
        count = self.connection.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        self.assertEqual(count, 3)
        self.assertTrue(login(self.connection, "alice", "senha-ficticia-alice"))


if __name__ == "__main__":
    unittest.main()
