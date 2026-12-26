import importlib.util
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).parents[1] / ".github/scripts/sync-values-table.py"


def load():
    spec = importlib.util.spec_from_file_location("sync_values_table_under_test", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def badge(version):
    return f"![AppVersion: {version}](https://img.shields.io/badge/AppVersion-{version}-informational?style=flat)"


OLD, NEW = badge("v0.22.2"), badge("v1.1.1")
ENGLISH = f"intro {NEW}\n\n## Values\n\n| Key |\n| new.row |\n\nfooter\n"


class SyncValuesTableTests(unittest.TestCase):
    def write(self, directory, name, text):
        (Path(directory) / name).write_text(text, encoding="utf-8")

    def test_replaces_only_the_values_tail_and_keeps_the_translation_above_it(self):
        module = load()
        with tempfile.TemporaryDirectory() as tmp:
            self.write(tmp, "README.md", ENGLISH)
            self.write(tmp, "README-ko.md", f"한국어 소개 {NEW}\n\n## Values\n\n| Key |\n| old.row |\n")
            changed = module.sync(Path(tmp), ("ko",))
            result = (Path(tmp) / "README-ko.md").read_text(encoding="utf-8")
        self.assertEqual(len(changed), 1)
        self.assertTrue(result.startswith(f"한국어 소개 {NEW}\n"))
        self.assertIn("new.row", result)
        self.assertNotIn("old.row", result)
        self.assertTrue(result.endswith("footer\n"))

    def test_copies_the_app_version_badge_and_keeps_the_rest_of_the_line(self):
        module = load()
        chart_badge = "![Version: 1.0.0](https://img.shields.io/badge/Version-1.0.0-informational?style=flat)"
        history = "v0.22.2 히스토리"
        with tempfile.TemporaryDirectory() as tmp:
            self.write(tmp, "README.md", ENGLISH)
            self.write(tmp, "README-ko.md", f"{chart_badge} {OLD} 끝\n{history}\n\n## Values\n\nold\n")
            module.sync(Path(tmp), ("ko",))
            result = (Path(tmp) / "README-ko.md").read_text(encoding="utf-8")
        self.assertTrue(result.startswith(f"{chart_badge} {NEW} 끝\n{history}\n"))

    def test_a_readme_without_exactly_one_app_version_badge_is_an_error(self):
        module = load()
        for head in ("소개", f"{OLD} {OLD}"):
            with self.subTest(head=head), tempfile.TemporaryDirectory() as tmp:
                self.write(tmp, "README.md", ENGLISH)
                self.write(tmp, "README-ko.md", f"{head}\n\n## Values\n\nold\n")
                with self.assertRaisesRegex(SystemExit, "README-ko.md has . AppVersion badges"):
                    module.sync(Path(tmp), ("ko",))

    def test_is_idempotent(self):
        module = load()
        with tempfile.TemporaryDirectory() as tmp:
            self.write(tmp, "README.md", ENGLISH)
            self.write(tmp, "README-ja.md", f"日本語 {OLD}\n\n## Values\n\nold\n")
            module.sync(Path(tmp), ("ja",))
            self.assertEqual(module.sync(Path(tmp), ("ja",)), [])

    def test_a_translation_without_a_values_heading_is_an_error(self):
        module = load()
        with tempfile.TemporaryDirectory() as tmp:
            self.write(tmp, "README.md", ENGLISH)
            self.write(tmp, "README-zh.md", "没有标题\n")
            with self.assertRaisesRegex(SystemExit, "README-zh.md has no '## Values' heading"):
                module.sync(Path(tmp), ("zh",))

    def test_the_committed_translations_match_the_english_readme(self):
        module = load()
        chart = module.CHART
        head, values = module.split_values((chart / "README.md").read_text(encoding="utf-8"), "README.md")
        app_version = module.app_version_badge(head, "README.md")
        for locale in module.LOCALES:
            name = f"README-{locale}.md"
            local_head, local_values = module.split_values((chart / name).read_text(encoding="utf-8"), name)
            stale = f"{name} is stale: run 'make docs' and commit"
            self.assertEqual(local_values, values, stale)
            self.assertEqual(module.app_version_badge(local_head, name), app_version, stale)


if __name__ == "__main__":
    unittest.main()
