#!/usr/bin/env python3
"""Copy the generated parts of the English chart README into the translated ones.

helm-docs only writes charts/hermes-agent/README.md. The Korean, Japanese and
Chinese READMEs keep the same table verbatim (it stays English on purpose, see
CONTRIBUTING.md "Documentation locales"), and a hand-maintained copy drifted: it
lacked rows for new values and kept an old default. `make docs` runs this after
helm-docs, and CI fails when the result differs from what is committed, so the
copies cannot go stale.

The Values section runs from the "## Values" heading to the end of the file in
every README, so this replaces that tail. Above it, only the AppVersion badge
changes: helm-docs writes it from Chart.yaml's appVersion, and without this copy
an image bump left the translations showing the previous Hermes version. The
chart Version badge belongs to release/sync-release-doc.mjs.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

CHART = Path(__file__).resolve().parents[2] / "charts" / "hermes-agent"
LOCALES = ("ko", "ja", "zh")
MARK = "\n## Values\n"
BADGE = re.compile(r"!\[AppVersion: [^\]\n]*\]\(https://img\.shields\.io/badge/AppVersion-[^)\n]*\)")


def split_values(text: str, name: str) -> tuple[str, str]:
    """Split a README into the part above `## Values` and the section itself."""
    index = text.find(MARK)
    if index < 0:
        raise SystemExit(f"error: {name} has no '## Values' heading")
    return text[:index], text[index:]


def app_version_badge(head: str, name: str) -> str:
    badges = BADGE.findall(head)
    if len(badges) != 1:
        raise SystemExit(f"error: {name} has {len(badges)} AppVersion badges, expected 1")
    return badges[0]


def sync(chart: Path = CHART, locales: tuple[str, ...] = LOCALES) -> list[Path]:
    """Rewrite each translated README. Returns the files that changed."""
    head, values = split_values((chart / "README.md").read_text(encoding="utf-8"), "README.md")
    badge = app_version_badge(head, "README.md")
    changed: list[Path] = []
    for locale in locales:
        path = chart / f"README-{locale}.md"
        text = path.read_text(encoding="utf-8")
        head, _ = split_values(text, path.name)
        updated = head.replace(app_version_badge(head, path.name), badge) + values
        if updated != text:
            path.write_text(updated, encoding="utf-8")
            changed.append(path)
    return changed


def main() -> int:
    for path in sync():
        print(f"synced the Values table and AppVersion badge into {path.relative_to(CHART.parents[1])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
