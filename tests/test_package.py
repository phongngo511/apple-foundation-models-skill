import json
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import refresh

SKILL = ROOT / "skills/apple-foundation-models"
PAGE = "foundationmodels/tool"


def fixture():
    fields = {"identifier": "/documentation/FoundationModels/Tool",
              "title": "Tool", "documentType": "symbol", "availability": ["iOS: 26.0.0 -"]}
    return ("<!--\n" + json.dumps(fields) + "\n-->\nDo not mirror this prose.\n"
            "[call](/documentation/FoundationModels/Tool/call(arguments:))\n"
            "[call](/documentation/FoundationModels/Tool/call(arguments:))\n"
            "[foreign](https://example.org)\n")


class IndexTests(unittest.TestCase):
    def test_collect_metadata_without_prose(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp) / (PAGE + ".md")
            target.parent.mkdir()
            target.write_text(fixture())
            result = refresh.render([PAGE], Path(tmp))
            self.assertIn("| 26.0 |", result)
            self.assertEqual(result.count("call%28arguments:%29"), 1)
            self.assertNotIn("example.org", result)
            self.assertNotIn("Do not mirror", result)

    def test_reject_mismatched_or_incomplete_payloads(self):
        for body in ("<html/>", fixture().replace("/Tool", "/Prompt"),
                     fixture().split("-->")[0] + "-->", fixture().replace("26.0.0 -", "beta")):
            with self.subTest(body=body), self.assertRaises(ValueError):
                refresh.parse(PAGE, body)

    def test_reject_paths_before_fetch(self):
        with patch.object(refresh, "read_page") as getter:
            for path in ("../a", "foundationmodels/../a", "https://example.org"):
                with self.assertRaises(ValueError):
                    refresh.render([path])
            getter.assert_not_called()

    def test_failed_refresh_and_drift_never_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            output, sources = path / "index.md", path / "sources.txt"
            output.write_text("preserve")
            sources.write_text(PAGE)
            with patch.object(refresh, "OUTPUT", output), patch.object(refresh, "SOURCES", sources), \
                 patch.object(sys, "argv", ["refresh"]), patch.object(sys, "stderr"), \
                 patch.object(sys, "stdout"):
                with patch.object(refresh, "read_page", return_value="bad"), self.assertRaises(SystemExit):
                    refresh.main()
                self.assertEqual(output.read_text(), "preserve")
                with patch.object(refresh, "read_page", return_value=fixture()):
                    sys.argv.append("--check")
                    self.assertEqual(refresh.main(), 1)
                    self.assertEqual(output.read_text(), "preserve")
                    sys.argv.pop()
                    self.assertEqual(refresh.main(), 0)
                    sys.argv.append("--check")
                    self.assertEqual(refresh.main(), 0)


class DistributionTests(unittest.TestCase):
    def test_plugin_manifests(self):
        versions, markets = set(), set()
        for client, path in [("codex", ".agents/plugins"), ("claude", ".claude-plugin")]:
            manifest = json.loads((ROOT / f".{client}-plugin/plugin.json").read_text())
            market = json.loads((ROOT / path / "marketplace.json").read_text())
            plugin, = market["plugins"]
            self.assertEqual(plugin["name"], SKILL.name)
            self.assertEqual(manifest["name"], plugin["name"])
            source = plugin["source"]
            self.assertEqual(source if isinstance(source, str) else source["path"], "./")
            self.assertEqual(manifest["license"], "MIT")
            versions.add(manifest["version"])
            markets.add(market["name"])
        self.assertEqual(len(versions), 1)
        self.assertEqual(markets, {"phongngo511-skills"})

    def test_skill_and_readme_links(self):
        entry = (SKILL / "SKILL.md").read_text()
        self.assertIn(f"name: {SKILL.name}\n", entry.split("---")[1])
        for file in [ROOT / "README.md", *SKILL.rglob("*.md")]:
            for url in re.findall(r"\]\(([^)\s]+)\)", file.read_text()):
                if url.startswith(("https://", "#")):
                    continue
                resolved = (file.parent / url.split("#")[0]).resolve()
                self.assertTrue(resolved.exists(), f"{file}: {url}")
                if file.parent.is_relative_to(SKILL):
                    self.assertTrue(resolved.is_relative_to(SKILL))

    def test_distributed_license_and_guides(self):
        self.assertEqual((ROOT / "LICENSE").read_bytes(), (SKILL / "LICENSE").read_bytes())
        self.assertIn("license: MIT", (SKILL / "SKILL.md").read_text().split("---")[1])
        refs = SKILL / "references"
        rows = re.findall(r"^\| (\d\d) \| (.*)", (refs / "coverage.md").read_text(), re.M)
        self.assertEqual([int(i) for i, _ in rows], list(range(1, 21)))
        for number, row in rows:
            self.assertIn(".md)", row, number)
        sessions = set(re.findall(r"/videos/play/(wwdc\d{4}/\d+)/\)", (refs / "wwdc.md").read_text()))
        readme = (ROOT / "README.md").read_text()
        self.assertIn(f"{len(sessions)} WWDC sessions", readme)
        self.assertIn(f"{len(list((SKILL / 'examples').glob('*.swift')))} Swift examples", readme)
        self.assertIn(f"{len(refresh.SOURCES.read_text().splitlines())} Apple Developer pages", readme)

    def test_source_manifest(self):
        paths = refresh.SOURCES.read_text().splitlines()
        self.assertEqual(paths, sorted(set(paths)))
        index = refresh.OUTPUT.read_text()
        for path in paths:
            self.assertRegex(path, r"^(foundationmodels|evaluations)(/[a-z0-9.-]+)*$")
            self.assertIn("(" + refresh.BASE + path + ")", index)


if __name__ == "__main__":
    unittest.main()
