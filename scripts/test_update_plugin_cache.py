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


FAKE_CLAUDE = r'''
import json
import os
import shutil
import sys
from pathlib import Path

root = Path.cwd()
home = Path(os.environ['CLAUDE_CONFIG_DIR'])
state_path = home / 'test-state.json'
state = json.loads(state_path.read_text()) if state_path.exists() else {'copies': 0, 'commands': []}
args = [arg for arg in sys.argv[1:] if arg != '--json']
state['commands'].append(args)
mode = os.environ.get('TEST_MODE', '')
selector = 'sample@local-test'
source = root / 'plugins/sample'

def finish(value, code=0):
    state_path.write_text(json.dumps(state))
    print(json.dumps(value, indent=2) if isinstance(value, list) else json.dumps(value))
    sys.exit(code)

def copy():
    state['copies'] += 1
    version = json.loads((source / '.claude-plugin/plugin.json').read_text())['version']
    cache = home / 'plugins/cache/local-test/sample' / version.replace('+', '-')
    shutil.rmtree(cache, ignore_errors=True)
    shutil.copytree(source, cache)
    if mode == 'claude-always-corrupt' or mode == 'claude-corrupt-once' and state['copies'] == 1:
        (cache / 'skills/example/SKILL.md').write_text('desatualizado')
    state['installed'] = {'id': selector, 'version': version, 'enabled': True, 'installPath': str(cache), 'readFromFolder': str(source)}

if args[:3] == ['plugin', 'marketplace', 'list']:
    registered = state.get('marketplacePath')
    finish([{'name': 'local-test', 'source': 'directory', 'path': registered}] if registered else [])
if args[:3] == ['plugin', 'marketplace', 'remove']:
    state.pop('marketplacePath', None)
    finish({'outcome': 'ok'})
if args[:3] == ['plugin', 'marketplace', 'add']:
    state['marketplacePath'] = args[3]
    print('Validando marketplace local')
    finish({'outcome': 'ok', 'marketplace': 'local-test'})
if args[:3] == ['plugin', 'marketplace', 'update']:
    finish({'outcome': 'ok'})
if args[:2] == ['plugin', 'list']:
    finish([state['installed']] if 'installed' in state else [])
if args[:2] == ['plugin', 'install']:
    copy()
    finish({'outcome': 'ok'})
if args[:2] == ['plugin', 'update']:
    version = json.loads((source / '.claude-plugin/plugin.json').read_text())['version']
    if state['installed']['version'] != version:
        copy()
    finish({'outcome': 'ok'})
if args[:2] == ['plugin', 'uninstall']:
    state.pop('installed', None)
    finish({'outcome': 'ok'})
finish({'outcome': 'error'}, 10)
'''


class UpdatePluginCacheTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="plugin-cache-test-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name) / "marketplace with spaces"
        self.home = Path(self.temporary.name) / "codex home"
        self.home.mkdir()
        self.claude_home = Path(self.temporary.name) / "claude home"
        self.claude_home.mkdir()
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
        self.claude_manifest = self.source / ".claude-plugin/plugin.json"
        self.claude_manifest.parent.mkdir()
        self.claude_manifest.write_text(json.dumps({"name": "sample"}))
        self.claude_catalog = self.root / ".claude-plugin/marketplace.json"
        self.claude_catalog.parent.mkdir()
        self.claude_catalog.write_text(json.dumps({"name": "local-test", "plugins": [{"name": "sample", "source": "./plugins/sample"}]}))
        binaries = self.root / "bin"
        binaries.mkdir()
        for name, program in (("codex", FAKE_CODEX), ("claude", FAKE_CLAUDE)):
            (binaries / name).write_text(f"#!{sys.executable}\n" + program)
            (binaries / name).chmod(0o755)
        self.environment = dict(
            os.environ, CODEX_HOME=str(self.home), CLAUDE_CONFIG_DIR=str(self.claude_home),
            PATH=str(binaries) + os.pathsep + os.environ["PATH"],
        )

    def run_script(self, mode="", plugin="sample", marketplace="local-test"):
        return subprocess.run(
            ["bash", str(self.root / "scripts/update-plugin-cache.sh"), plugin, marketplace],
            cwd=self.root, env=dict(self.environment, TEST_MODE=mode),
            text=True, capture_output=True, timeout=15,
        )

    def state(self):
        return json.loads((self.home / "test-state.json").read_text())

    def claude_state(self):
        return json.loads((self.claude_home / "test-state.json").read_text())

    def assert_valid_claude_cache(self):
        version = json.loads(self.claude_manifest.read_text())["version"]
        self.assertTrue(version.startswith("1.2.3+claude."))
        self.assertEqual(version.split("+claude.")[1], json.loads(self.manifest.read_text())["version"].split("+codex.")[1])
        installed = self.claude_state()["installed"]
        self.assertEqual(installed["version"], version)
        cache = Path(installed["installPath"])
        self.assertTrue(cache.is_relative_to(self.claude_home))
        source_files = {str(p.relative_to(self.source)): p.read_bytes() for p in self.source.rglob("*") if p.is_file()}
        cache_files = {str(p.relative_to(cache)): p.read_bytes() for p in cache.rglob("*") if p.is_file()}
        self.assertEqual(source_files, cache_files)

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
        self.assert_valid_claude_cache()
        self.assertEqual(self.claude_state()["copies"], 2)
        self.assertIn(["plugin", "update", "sample@local-test"], self.claude_state()["commands"])
        self.assertNotIn(["plugin", "uninstall", "sample@local-test"], self.claude_state()["commands"])
        self.assertIn("Atualização comprovada (Claude Code)", result.stdout)

    def test_claude_recovers_corrupted_cache(self):
        result = self.run_script("claude-corrupt-once")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Tentando recuperar a instalação do plugin no Claude Code", result.stderr)
        self.assertIn(["plugin", "uninstall", "sample@local-test"], self.claude_state()["commands"])
        self.assert_valid_claude_cache()

    def test_claude_persistent_corruption_returns_failure(self):
        result = self.run_script("claude-always-corrupt")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Recuperação falhou no Claude Code", result.stderr)
        self.assertNotIn("Atualização comprovada (Claude Code)", result.stdout)

    def test_claude_wrong_marketplace_source_is_repaired(self):
        (self.claude_home / "test-state.json").write_text(json.dumps({"copies": 0, "commands": [], "marketplacePath": str(self.root / "old-root")}))
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.claude_state()["marketplacePath"], str(self.root))
        self.assertIn(["plugin", "marketplace", "remove", "local-test"], self.claude_state()["commands"])
        self.assert_valid_claude_cache()

    def test_plugin_absent_from_claude_catalog_skips_claude(self):
        self.claude_catalog.write_text(json.dumps({"name": "local-test", "plugins": []}))
        original = self.claude_manifest.read_bytes()
        result = self.run_script()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("atualização no Claude Code não aplicável", result.stdout)
        self.assertEqual(self.claude_manifest.read_bytes(), original)
        self.assertFalse((self.claude_home / "test-state.json").exists())
        self.assert_valid_cache()

    def test_missing_claude_cli_does_not_modify_manifests(self):
        (self.root / "bin/claude").unlink()
        self.environment["PATH"] = str(self.root / "bin") + os.pathsep + "/usr/bin" + os.pathsep + "/bin"
        if shutil.which("claude", path=self.environment["PATH"]):
            self.skipTest("claude disponível no PATH do sistema")
        original = self.manifest.read_bytes()
        result = self.run_script()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("CLI claude não encontrado", result.stderr)
        self.assertEqual(self.manifest.read_bytes(), original)
        self.assertFalse((self.home / "test-state.json").exists())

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
