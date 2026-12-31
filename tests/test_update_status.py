"""Exercise update status with synthetic responses only."""
import importlib
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError, URLError

from cryptography.fernet import Fernet


class UpdateStatusTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        scratch = tempfile.TemporaryDirectory()
        cls.addClassCleanup(scratch.cleanup)
        previous = os.getcwd()
        try:
            os.chdir(scratch.name)
            os.mkdir("frontend")
            with patch.dict(os.environ, {"REPORTFORGE_SECRET_KEY": Fernet.generate_key().decode()}):
                cls.module = importlib.import_module("backend.main")
        finally:
            os.chdir(previous)

    def check(self, payload=None, error=None):
        result = MagicMock()
        result.__enter__.return_value.read.return_value = json.dumps(payload).encode()
        with patch.object(self.module, "APP_VERSION", "1.1.0"), \
             patch.object(self.module.urllib.request, "urlopen", return_value=result,
                          side_effect=error) as call:
            value = self.module.update()
        self.assertEqual(call.call_args.kwargs["timeout"], 4)
        self.assertEqual(value["current"], "1.1.0")
        return value

    def test_stable_versions_use_numeric_order_and_pad_short_versions(self):
        self.assertEqual(self.module.version_key("v1.1"), (1, 1, 0))
        self.assertEqual(self.module.version_key("1.1.0"), (1, 1, 0))
        self.assertIsNone(self.module.version_key("vv1.2.0"))
        self.assertIsNone(self.module.version_key("v1.2.0-beta"))
        self.assertIsNone(self.module.version_key("1.02.0"))
        self.assertIsNone(self.module.version_key(None))

    def test_newer_release(self):
        value = self.check({"tag_name": "v1.10.0"})
        self.assertEqual(value["status"], "available")
        self.assertTrue(value["available"])
        self.assertEqual(value["latest"], "1.10.0")

    def test_same_or_older_release_never_prompts_update(self):
        for tag in ("v1.1", "v1.1.0", "v1.0.9"):
            with self.subTest(tag=tag):
                value = self.check({"tag_name": tag})
                self.assertEqual(value["status"], "no_newer_release")
                self.assertFalse(value["available"])

    def test_no_published_release(self):
        value = self.check(error=HTTPError("https://fixture.invalid", 404, "Not Found", {}, None))
        self.assertEqual(value["status"], "no_release")
        self.assertFalse(value["available"])
        self.assertIsNone(value["latest"])

    def test_network_and_invalid_release_never_claim_current(self):
        for payload in ({}, [], {"tag_name": "nightly"}, {"tag_name": "v2.0.0", "draft": True},
                        {"tag_name": "v2.0.0", "prerelease": True}):
            with self.subTest(payload=payload):
                value = self.check(payload)
                self.assertEqual(value["status"], "unavailable")
                self.assertFalse(value["available"])
                self.assertIsNone(value["latest"])
        for error in (URLError("offline"), TimeoutError(), HTTPError(
            "https://fixture.invalid", 403, "Forbidden", {}, None
        )):
            value = self.check(error=error)
            self.assertEqual(value["status"], "unavailable")
            self.assertFalse(value["available"])
            self.assertIsNone(value["latest"])

    @unittest.skipUnless(shutil.which("node"), "Node is needed for the browser-script smoke test")
    def test_actual_frontend_update_handler(self):
        script = r"""
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
let payload, offline = false, messages = [];
const context = {
  fetch: async () => {
    if (offline) throw Error('offline');
    return { ok: true, json: async () => payload };
  }
};
const source = fs.readFileSync(process.argv[1], 'utf8').trimEnd();
assert.ok(source.endsWith('load().then(dashboard);'));
vm.createContext(context);
vm.runInContext(source.slice(0, -'load().then(dashboard);'.length), context);
context.toast = msg => messages.push(msg);
(async () => {
  for (const [response, expected] of [
    [{status: 'available', available: true, latest: '1.10.0'}, 'Update available: 1.10.0'],
    [{status: 'no_newer_release', available: false}, 'No newer release found'],
    [{status: 'no_release', available: false}, 'No published release found'],
    [{status: 'unavailable', available: false}, 'Unable to check for updates. Try again.'],
    [{available: false}, 'Unable to check for updates. Try again.']
  ]) {
    payload = response;
    await context.updates();
    assert.equal(messages.pop(), expected);
  }
  offline = true;
  await context.updates();
  assert.equal(messages.pop(), 'Unable to check for updates. Try again.');
})().catch(err => { console.error(err); process.exitCode = 1; });
"""
        source = Path(__file__).resolve().parents[1] / "frontend" / "app.js"
        subprocess.run(["node", "-e", script, str(source)], check=True, timeout=15)
