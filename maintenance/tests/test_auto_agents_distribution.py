"""Check the Coding to Auto Agents split at the package boundary."""
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
PACKAGE = ROOT / "plugins/auto-agents"
LEDGERS = {
    "cogine-orchestrator": "~/cogine-orchestrator.md",
    "cogine-multirepo-worker": "~/.codex/state/cogine-multirepo-worker/ledger.md",
}


class AutoAgentsDistributionTests(unittest.TestCase):
    def test_both_catalogs_resolve_the_same_package(self):
        versions = set()
        for catalog, host in [
            (".agents/plugins/marketplace.json", ".codex-plugin"),
            (".claude-plugin/marketplace.json", ".claude-plugin"),
        ]:
            entries = json.loads((ROOT / catalog).read_text())["plugins"]
            entry, = [item for item in entries if item["name"] == PACKAGE.name]
            source = entry["source"]
            if host == ".codex-plugin":
                source = source["path"]
            self.assertEqual(ROOT / source, PACKAGE)
            manifest = json.loads((PACKAGE / host / "plugin.json").read_text())
            self.assertEqual(manifest["name"], PACKAGE.name)
            versions.add(manifest["version"])
            if host == ".claude-plugin":
                self.assertEqual(entry["version"], manifest["version"])
        self.assertEqual(len(versions), 1)

    def test_explicit_commands_keep_separate_worker_state(self):
        skills = PACKAGE / "skills"
        self.assertEqual({p.parent.name for p in skills.glob("*/SKILL.md")}, set(LEDGERS))
        for name, path in LEDGERS.items():
            text = (skills / name / "SKILL.md").read_text()
            frontmatter = text.split("---", 2)[1].splitlines()
            self.assertIn(f"name: {name}", frontmatter)
            self.assertIn("disable-model-invocation: true", frontmatter)
            self.assertIn("allow_implicit_invocation: false", (skills / name / "agents/openai.yaml").read_text())
            self.assertEqual([p for p in LEDGERS.values() if p in text], [path])
            self.assertFalse((ROOT / "plugins/coding-engineer-skills/skills" / name).exists())
