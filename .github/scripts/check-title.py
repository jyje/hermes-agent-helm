#!/usr/bin/env python3
"""Check a PR title or commit message against the repository's emoji and type pairs.

The pairs come from .claude/skills/git-commit-helper/SKILL.md, so that table stays the
only list to edit. A squash merge uses the PR title as the commit subject on main.

  check-title.py --title "<PR title>"      a title without an emoji only gets a warning
  check-title.py --commit-msg-file <path>  strict, for the commit-msg hook
"""
import argparse
import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parents[2] / ".claude/skills/git-commit-helper/SKILL.md"
ROW = re.compile(r"^\|\s*(\S+)\s*\|\s*`([a-z]+)`\s*\|", re.M)
TITLE = re.compile(r"^(?:(?P<emoji>[^\w\s]+) )?(?P<type>[a-z]+)(?:\((?P<domain>[^()]+)\))?!?: (?P<text>\S.*)$")
# Lines that must not reach a commit message, with what to do about each.
FORBIDDEN = (
    (re.compile(r"claude-session:|claude\.ai/code/session", re.I), "remove the session line or link"),
    (re.compile(r"^co-authored-by:.*(claude|anthropic)|generated with \[?claude", re.I | re.M),
     "remove the AI attribution line"),
    (re.compile(r"\b(close[sd]?|fix(es|ed)?|resolve[sd]?):?\s+([\w.-]+/[\w.-]+)?#\d+", re.I),
     "write `Related to #N`: a merge must not close an issue"),
)
HINT = "`🛠️ fix` is an intentional functional or configuration change. `🐛 bug` corrects code that was wrong."


def plain(emoji):
    """Drop the variation selector: some tools strip it."""
    return emoji.replace("\ufe0f", "")


def load_pairs(path=SKILL):
    pairs = {kind: emoji for emoji, kind in ROW.findall(path.read_text(encoding="utf-8"))}
    if len(pairs) < 10:
        raise SystemExit(f"error: could not read the type table in {path}")
    return pairs


def check(title, pairs, strict=False):
    """Return (errors, warnings) for one title."""
    match = TITLE.match(title)
    if not match:
        message = "expected `<emoji> <type>(<domain>): <title>`"
        has_emoji = bool(title) and ord(title[0]) > 0x2000
        return ([message], []) if strict or has_emoji else ([], [message])
    emoji, kind = match["emoji"], match["type"]
    if not emoji:
        message = f"no emoji before `{kind}`"
        return ([message], []) if strict else ([], [message])
    errors = []
    if kind not in pairs:
        errors.append(f"unknown type `{kind}`; use one of: {', '.join(sorted(pairs))}")
    elif plain(emoji) != plain(pairs[kind]):
        errors.append(f"`{kind}` goes with {pairs[kind]}, not {emoji}")
        if kind in ("fix", "bug"):
            errors.append(HINT)
    if not match["domain"] and kind != "init":
        errors.append("the domain is missing, for example `fix(examples): ...`")
    if match["text"][0].isupper():
        errors.append("the text after the colon starts with a lowercase letter")
    return errors, []


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--title")
    source.add_argument("--commit-msg-file", type=Path)
    parser.add_argument("--table", type=Path, default=SKILL, help="file with the type table")
    args = parser.parse_args(argv)
    strict = args.commit_msg_file is not None
    body = args.commit_msg_file.read_text(encoding="utf-8") if strict else args.title
    lines = [line for line in body.splitlines() if not line.startswith("#")]
    title = next((line.strip() for line in lines if line.strip()), "")
    if strict and re.match(r"(Merge|Revert|fixup!|squash!) ?", title):
        return 0
    errors, warnings = check(title, load_pairs(args.table), strict)
    if strict:
        errors += [advice for pattern, advice in FORBIDDEN if pattern.search("\n".join(lines))]
    for message in warnings:
        print(f"warning: {message}")
    for message in errors:
        print(f"error: {message}", file=sys.stderr)
    if errors:
        print("See CONTRIBUTING.md, \"`fix` versus `bug`\".", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
