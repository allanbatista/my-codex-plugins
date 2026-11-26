import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


FAKE_CODEX = r'''
import json
import os
import shutil
import sys
import time
from pathlib import Path

root = Path.cwd()
home = Path(os.environ['CODEX_HOME'])
state_path = home / 'test-state.json'
state = json.loads(state_path.read_text()) if state_path.exists() else {'adds': 0, 'commands': []}
args = sys.argv[1:]
state['commands'].append(args)
mode = os.environ.get('TEST_MODE', '')
plugin = 'sample'
selector = 'sample@local-test'
source = root / 'plugins' / plugin

def finish(value, code=0):
    state_path.write_text(json.dumps(state))
    print(json.dumps(value))
    sys.exit(code)

if args[:3] == ['plugin', 'marketplace', 'list']:
    registered = state.get('marketplaceRoot')
    finish({'marketplaces': [{'name': 'local-test', 'root': registered}] if registered else []})
if args[:3] == ['plugin', 'marketplace', 'remove']:
    state.pop('marketplaceRoot', None)
    finish({})
if args[:3] == ['plugin', 'marketplace', 'add']:
    state['marketplaceRoot'] = args[3]
    finish({'marketplaceName': 'local-test', 'installedRoot': args[3]})
if args[:2] == ['plugin', 'remove']:
    if mode == 'remove-fails':
        finish({'error': 'remoção recusada'}, 9)
    shutil.rmtree(home / 'plugins/cache/local-test/sample', ignore_errors=True)
    state.pop('installed', None)
    finish({})
if args[:2] == ['plugin', 'add']:
    state['adds'] += 1
    attempt = state['adds']
    if mode == 'add-fails-once' and attempt == 1:
        finish({'error': 'falha transitória'}, 8)
    if mode == 'slow':
        time.sleep(0.1)
    manifest = json.loads((source / '.codex-plugin/plugin.json').read_text())
    version = manifest['version']
    cache = home / 'plugins/cache/local-test/sample' / version
    shutil.copytree(source, cache, dirs_exist_ok=True)
    if mode == 'always-corrupt' or mode in {'corrupt-once', 'remove-fails'} and attempt == 1:
        (cache / 'skills/example/SKILL.md').write_text('desatualizado')
    if mode == 'missing-once' and attempt == 1:
        (cache / 'skills/example/SKILL.md').unlink()
    if mode == 'extra-once' and attempt == 1:
        (cache / 'orphan.txt').write_text('arquivo removido da fonte')
    if mode == 'mode-once' and attempt == 1:
        (cache / 'skills/example/SKILL.md').chmod(0o755)
    if mode == 'source-changes-once' and attempt == 1:
        with (source / 'skills/example/SKILL.md').open('a') as file:
            file.write('\nAlteração concorrente.\n')
    state['installed'] = {
        'pluginId': selector, 'version': version,
        'installed': True, 'enabled': not (mode == 'disabled-once' and attempt == 1),
        'source': {'source': 'local', 'path': str(source)},
    }
    if mode == 'stale-once' and attempt == 1:
        version = '0.0.0'
    if mode == 'invalid-json-once' and attempt == 1:
        finish(None)
    if mode == 'missing-path-once' and attempt == 1:
        cache = ''
    if mode == 'source-path-once' and attempt == 1:
        cache = source
    if mode == 'invalid-source-once' and attempt == 1:
        state['installed']['source'] = None
    finish({'pluginId': selector, 'version': version, 'installedPath': str(cache)})
if args[:2] == ['plugin', 'list']:
    if mode == 'invalid-list-once' and state['adds'] == 1:
        finish({'installed': None})
    finish({'installed': [state['installed']] if 'installed' in state else [], 'available': []})
finish({'error': 'comando desconhecido'}, 10)
'''


class UpdatePluginCacheTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="plugin-cache-test-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name) / "marketplace with spaces"
        self.home = Path(self.temporary.name) / "codex home"
        self.home.mkdir()
        (self.root / "scripts").mkdir(parents=True)
        shutil.copy2(Path(__file__).with_name("update-plugin-cache.sh"), self.root / "scripts/update-plugin-cache.sh")
        self.source = self.root / "plugins/sample"
        (self.source / ".codex-plugin").mkdir(parents=True)
        self.manifest = self.source / ".codex-plugin/plugin.json"
        self.manifest.write_text(json.dumps({"name": "sample", "version": "1.2.3+old", "skills": "./skills/"}))
        (self.source / "skills/example").mkdir(parents=True)
        (self.source / "skills/example/SKILL.md").write_text("---\nname: example\ndescription: Exemplo\n---\nConteúdo atual.\n")
        catalog = self.root / ".agents/plugins/marketplace.json"
        catalog.parent.mkdir(parents=True)
        catalog.write_text(json.dumps({"name": "local-test", "plugins": [{"name": "sample", "source": {"source": "local", "path": "./plugins/sample"}}]}))
        binary = self.root / "bin/codex"
        binary.parent.mkdir()
        binary.write_text(f"#!{sys.executable}\n" + FAKE_CODEX)
        binary.chmod(0o755)
        self.environment = dict(os.environ, CODEX_HOME=str(self.home), PATH=str(binary.parent) + os.pathsep + os.environ["PATH"])

    def run_script(self, mode="", plugin="sample", marketplace="local-test"):
        return subprocess.run(
            ["bash", str(self.root / "scripts/update-plugin-cache.sh"), plugin, marketplace],
            cwd=self.root, env=dict(self.environment, TEST_MODE=mode),
            text=True, capture_output=True, timeout=15,
        )

    def state(self):
        return json.loads((self.home / "test-state.json").read_text())

    def assert_valid_cache(self):
        version = json.loads(self.manifest.read_text())["version"]
        self.assertTrue(version.startswith("1.2.3+codex."))
        cache = self.home / "plugins/cache/local-test/sample" / version
        source_files = {str(p.relative_to(self.source)): p.read_bytes() for p in self.source.rglob("*") if p.is_file()}
        cache_files = {str(p.relative_to(cache)): p.read_bytes() for p in cache.rglob("*") if p.is_file()}
        self.assertEqual(source_files, cache_files)

    def test_install_and_repeat_update(self):
        self.assertEqual(self.run_script().returncode, 0)
        previous = json.loads(self.manifest.read_text())["version"]
        (self.source / "skills/example/SKILL.md").write_text("Conteúdo novo.")
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotEqual(previous, json.loads(self.manifest.read_text())["version"])
        self.assert_valid_cache()
        self.assertEqual(self.state()["adds"], 2)
        self.assertFalse(any(command[:2] == ["plugin", "remove"] for command in self.state()["commands"]))

    def test_runs_with_python3_without_python_command(self):
        binary_directory = self.root / "bin"
        for name in ("bash", "dirname", "python3"):
            (binary_directory / name).symlink_to(shutil.which(name))
        self.environment["PATH"] = str(binary_directory)
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Atualização comprovada", result.stdout)
        self.assert_valid_cache()

    def test_recovers_installation_faults(self):
        for mode in ("corrupt-once", "missing-once", "extra-once", "mode-once", "stale-once", "disabled-once", "source-changes-once", "add-fails-once", "remove-fails", "invalid-json-once", "missing-path-once", "source-path-once", "invalid-source-once", "invalid-list-once"):
            with self.subTest(mode=mode):
                (self.home / "test-state.json").unlink(missing_ok=True)
                result = self.run_script(mode)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("Tentando recuperar", result.stderr)
                self.assertEqual(self.state()["adds"], 2)
                self.assertTrue(any(command[:3] == ["plugin", "remove", "sample@local-test"] for command in self.state()["commands"]))
                self.assert_valid_cache()

    def test_wrong_marketplace_source_is_repaired(self):
        state_path = self.home / "test-state.json"
        state_path.write_text(json.dumps({"adds": 0, "commands": [], "marketplaceRoot": str(self.root / "old-root")}))
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.state()["marketplaceRoot"], str(self.root))
        self.assertTrue(any(command[:4] == ["plugin", "marketplace", "remove", "local-test"] for command in self.state()["commands"]))
        self.assert_valid_cache()

    def test_persistent_corruption_returns_failure(self):
        result = self.run_script("always-corrupt")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Recuperação falhou", result.stderr)
        self.assertIn("skills/example/SKILL.md", result.stderr)
        self.assertNotIn("Atualização comprovada", result.stdout)
        self.assertEqual(self.state()["adds"], 2)

    def test_invalid_inputs_do_not_modify_manifest_or_installation(self):
        original = self.manifest.read_bytes()
        for plugin, marketplace in (("../sample", "local-test"), ("sample", ""), ("unknown", "local-test"), ("sample", "wrong-marketplace")):
            with self.subTest(plugin=plugin, marketplace=marketplace):
                self.assertNotEqual(self.run_script(plugin=plugin, marketplace=marketplace).returncode, 0)
                self.assertEqual(self.manifest.read_bytes(), original)
                self.assertFalse((self.home / "test-state.json").exists())

    def test_invalid_manifest_does_not_uninstall(self):
        for version in (None, "", " ", 42):
            with self.subTest(version=version):
                self.manifest.write_text(json.dumps({"name": "sample", "version": version}))
                original = self.manifest.read_bytes()
                self.assertNotEqual(self.run_script().returncode, 0)
                self.assertEqual(self.manifest.read_bytes(), original)
                self.assertFalse((self.home / "test-state.json").exists())

    def commit_manifest(self):
        for arguments in (
            ["init", "--quiet"],
            ["add", "plugins/sample/.codex-plugin/plugin.json"],
            ["-c", "user.name=Test", "-c", "user.email=test@example.invalid", "commit", "--quiet", "-m", "Add manifest"],
        ):
            subprocess.run(["git", *arguments], cwd=self.root, check=True, capture_output=True, timeout=10)

    def test_missing_tracked_manifest_is_restored(self):
        self.commit_manifest()
        self.manifest.unlink()
        self.manifest.parent.rmdir()
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Manifesto restaurado do Git", result.stdout)
        self.assert_valid_cache()

    def test_missing_untracked_manifest_does_not_install(self):
        self.manifest.unlink()
        result = self.run_script()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Manifesto ausente", result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        self.assertFalse(self.manifest.exists())
        self.assertFalse((self.home / "test-state.json").exists())

    def test_invalid_tracked_manifest_is_not_restored(self):
        for content in ("{", "[]", '{"name": "other", "version": "1.2.3"}'):
            with self.subTest(content=content):
                self.manifest.write_text(content)
                self.commit_manifest()
                self.manifest.unlink()
                result = self.run_script()
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn("Traceback", result.stderr)
                self.assertFalse(self.manifest.exists())
                self.assertFalse((self.home / "test-state.json").exists())

    def test_parallel_updates_are_serialized(self):
        arguments = ["bash", str(self.root / "scripts/update-plugin-cache.sh"), "sample", "local-test"]
        environment = dict(self.environment, TEST_MODE="slow")
        first = subprocess.Popen(arguments, cwd=self.root, env=environment, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        second = subprocess.Popen(arguments, cwd=self.root, env=environment, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        for process in (first, second):
            stdout, stderr = process.communicate(timeout=15)
            self.assertEqual(process.returncode, 0, stderr)
            self.assertIn("Atualização comprovada", stdout)
        self.assertEqual(self.state()["adds"], 2)
        self.assert_valid_cache()


if __name__ == "__main__":
    unittest.main()
