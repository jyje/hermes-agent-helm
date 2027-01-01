import contextlib
import importlib.util
import io
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parents[1] / ".github/scripts/check-title.py"
INSTALLER = Path(__file__).parents[1] / ".githooks/install.sh"
spec = importlib.util.spec_from_file_location("check_title_under_test", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def run(*argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        code = module.main(list(argv))
    return code, out.getvalue()


def run_commit(message):
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "msg"
        path.write_text(message, encoding="utf-8")
        return run("--commit-msg-file", str(path))


class CheckTitleTests(unittest.TestCase):
    def test_accepts_every_pair_in_the_skill_table(self):
        for kind, emoji in module.load_pairs().items():
            self.assertEqual(run("--title", f"{emoji} {kind}(chart): change it")[0], 0, kind)

    def test_rejects_the_bug_emoji_on_a_fix(self):
        code, out = run("--title", "🐛 fix(examples): use another model")
        self.assertEqual(code, 1)
        self.assertIn("🛠️", out)
        self.assertIn("intentional", out)

    def test_accepts_an_emoji_without_its_variation_selector(self):
        self.assertEqual(run("--title", "🛠 fix(gemini): use another model")[0], 0)

    def test_accepts_titles_that_automation_writes(self):
        for title in ("🚀 release(hermes-agent): v1.37.2", "🤖 ci(deps): bump x from 1 to 2"):
            self.assertEqual(run("--title", title)[0], 0, title)

    def test_titles_written_in_workflows_and_scripts_follow_the_table(self):
        written = []
        for path in sorted((SCRIPT.parents[1]).rglob("*")):
            if path.suffix in (".yaml", ".yml", ".py", ".mjs", ".sh") and path != SCRIPT:
                for title in re.findall(r"""["']([^\w\s"'`$]+ [a-z]+(?:\([^)]*\))?: [^"'\n]+)["']""", path.read_text(encoding="utf-8")):
                    written.append(title)
                    self.assertEqual(run_commit(title + "\n")[0], 0, f"{path.name}: {title}")
        self.assertTrue(any("propose chart" in title for title in written), written)
        self.assertTrue(any("bump hermes-agent image" in title for title in written), written)

    def test_rejects_unknown_type_missing_domain_and_capital(self):
        for title in ("👷 ci(test): add a scenario", "🔧 update(chart): x", "✨ feat: x", "✨ feat(chart): Add x"):
            self.assertEqual(run("--title", title)[0], 1, title)

    def test_plain_conventional_title_only_warns_on_a_pull_request(self):
        code, out = run("--title", "feat(chart): add a value")
        self.assertEqual(code, 0)
        self.assertIn("warning", out)
        self.assertEqual(run_commit("feat(chart): add a value\n")[0], 1)

    def test_commit_message_skips_comments_and_merges(self):
        self.assertEqual(run_commit("# comment\n🐛 bug(chart): correct a typo in a key\n\nWhy.\n")[0], 0)
        self.assertEqual(run_commit("Merge branch 'main' into x\n")[0], 0)

    def test_commit_message_rejects_forbidden_lines(self):
        for line in (
            "Claude-Session: x",
            "Co-Authored-By: Claude <noreply@anthropic.com>",
            "Generated with [Claude Code](https://claude.com/claude-code)",
            "Fixes #12",
            "closes jyje/hermes-agent-helm#12",
        ):
            self.assertEqual(run_commit(f"🐛 bug(chart): correct a key\n\n{line}\n")[0], 1, line)
        self.assertEqual(run_commit("🐛 bug(chart): correct a key\n\nRelated to #12\n")[0], 0)


class CommitHookTests(unittest.TestCase):
    """Run the installed hook through real commits in a temporary repository."""

    BAD, GOOD = "🐛 fix(chart): use another model", "🛠️ fix(chart): use another model"

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_") and k != "COMMIT_CHECK"}
        self.env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull)
        self.git("init", "-q")
        for key, value in (("user.name", "t"), ("user.email", "t@example.com")):
            self.git("config", key, value)
        subprocess.run(["sh", str(INSTALLER)], cwd=self.repo, env=self.env, check=True, capture_output=True)

    def git(self, *args, **env):
        return subprocess.run(["git", *args], cwd=self.repo, env={**self.env, **env}, capture_output=True, text=True)

    def commit(self, title, **env):
        return self.git("commit", "--allow-empty", "-q", "-m", title, **env)

    def test_only_warns_until_it_is_required(self):
        result = self.commit(self.BAD)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("not required here", result.stderr)

    def test_config_value_blocks_a_wrong_pair_without_repository_files(self):
        self.git("config", "commitcheck.mode", "required")
        self.assertNotEqual(self.commit(self.BAD).returncode, 0)
        self.assertEqual(self.commit(self.GOOD).returncode, 0)

    def test_environment_can_require_the_check_but_not_relax_it(self):
        self.assertNotEqual(self.commit(self.BAD, COMMIT_CHECK="required").returncode, 0)
        self.git("config", "commitcheck.mode", "required")
        self.assertNotEqual(self.commit(self.BAD, COMMIT_CHECK="off").returncode, 0)

    def test_installer_keeps_a_hook_that_it_did_not_write(self):
        hook = self.repo / ".git/hooks/commit-msg"
        hook.write_text("#!/bin/sh\nexit 0\n")
        result = subprocess.run(["sh", str(INSTALLER)], cwd=self.repo, env=self.env, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(hook.read_text(), "#!/bin/sh\nexit 0\n")


if __name__ == "__main__":
    unittest.main()
