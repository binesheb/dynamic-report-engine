"""Regression checks for external-database error handling; no network is used."""
import importlib
import os
import tempfile
import sqlite3
import unittest
from unittest.mock import MagicMock, patch

from cryptography.fernet import Fernet
from fastapi import HTTPException


class ExternalDatabaseErrors(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Import into an isolated working directory, never the operator's data/.
        cls.tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        previous = os.getcwd()
        try:
            os.chdir(cls.tmp.name)
            os.mkdir("frontend")
            with patch.dict(os.environ, {"REPORTFORGE_SECRET_KEY": Fernet.generate_key().decode()}):
                cls.module = importlib.import_module("backend.main")
        finally:
            os.chdir(previous)

    def setUp(self):
        self.engine = MagicMock()
        self.conn = self.engine.connect.return_value.__enter__.return_value
        self.injected = "synthetic driver detail; not suitable for a client"
        self.row = {"id": 1}
        self.config = self.module.Connection(
            name="fixture", db_type="postgresql", host="fixture.invalid",
            database_name="fixture", username="fixture", password="fake",
        )

    def test_connection_failure_is_generic_and_disposes_engine(self):
        self.conn.execute.side_effect = RuntimeError(self.injected)
        with patch.object(self.module, "create_engine", return_value=self.engine):
            with self.assertRaises(HTTPException) as caught:
                self.module.testconnection(self.config)
        self.assertEqual(caught.exception.status_code, 400)
        self.assertNotIn(self.injected, caught.exception.detail)
        self.engine.dispose.assert_called_once()

    def test_connection_success_disposes_engine(self):
        with patch.object(self.module, "create_engine", return_value=self.engine):
            self.assertTrue(self.module.testconnection(self.config)["ok"])
        self.engine.dispose.assert_called_once()

    def test_query_failure_is_generic_and_disposes_engine(self):
        self.conn.execute.side_effect = RuntimeError(self.injected)
        fake_db = MagicMock()
        fake_db.execute.return_value.fetchone.return_value = self.row
        with patch.object(self.module, "db", return_value=fake_db), \
             patch.object(self.module, "connection_url", return_value="fixture"), \
             patch.object(self.module, "create_engine", return_value=self.engine):
            with self.assertRaises(HTTPException) as caught:
                self.module.execute("SELECT 1", 1)
        self.assertEqual(caught.exception.status_code, 400)
        self.assertNotIn(self.injected, caught.exception.detail)
        self.engine.dispose.assert_called_once()

    def test_query_success_disposes_engine(self):
        fake_db = MagicMock()
        fake_db.execute.return_value.fetchone.return_value = self.row
        result = self.conn.execute.return_value
        result.keys.return_value = ["value"]
        result.fetchmany.return_value = [(1,)]
        with patch.object(self.module, "db", return_value=fake_db), \
             patch.object(self.module, "connection_url", return_value="fixture"), \
             patch.object(self.module, "create_engine", return_value=self.engine):
            self.assertEqual(self.module.execute("SELECT 1", 1),
                             {"columns": ["value"], "rows": [{"value": 1}]})
        result.fetchmany.assert_called_once_with(1000)
        self.engine.dispose.assert_called_once()

    def test_engine_creation_failure_is_generic(self):
        with patch.object(self.module, "create_engine", side_effect=RuntimeError(self.injected)):
            with self.assertRaises(HTTPException) as caught:
                self.module.testconnection(self.config)
        self.assertEqual(caught.exception.status_code, 400)
        self.assertNotIn(self.injected, caught.exception.detail)

    def test_local_query_success_closes_connection(self):
        fake_db = MagicMock()
        result = fake_db.execute.return_value
        result.fetchmany.return_value = [{"value": 1}]
        result.description = [("value",)]
        with patch.object(self.module, "db", return_value=fake_db):
            self.assertEqual(self.module.execute("SELECT 1"),
                             {"columns": ["value"], "rows": [{"value": 1}]})
        result.fetchmany.assert_called_once_with(1000)
        fake_db.close.assert_called_once()

    def test_local_query_failure_is_generic_and_closes_connection(self):
        fake_db = MagicMock()
        fake_db.execute.side_effect = sqlite3.OperationalError(self.injected)
        with patch.object(self.module, "db", return_value=fake_db):
            with self.assertRaises(HTTPException) as caught:
                self.module.execute("SELECT 1")
        self.assertEqual(caught.exception.status_code, 400)
        self.assertNotIn(self.injected, caught.exception.detail)
        fake_db.close.assert_called_once()

    def test_local_database_open_failure_is_generic(self):
        with patch.object(self.module, "db", side_effect=sqlite3.OperationalError(self.injected)):
            with self.assertRaises(HTTPException) as caught:
                self.module.execute("SELECT 1")
        self.assertEqual(caught.exception.status_code, 400)
        self.assertNotIn(self.injected, caught.exception.detail)
