"""publish, run as a command on a scratch archive, with a stand-in for gh that records its calls."""

import json
import os
import subprocess
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "ai-trend-tracker"
OLD, NEW, COVERED = "https://a.example/old", "https://a.example/new", "https://a.example/covered"
GH = """#!/bin/sh
[ "$2" = view ] && exit 1
echo "$3" >> "$GH_LOG"
"""


class Publish(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = Path(folder.name)
        (self.home / "bin").mkdir()
        (self.home / "bin/gh").write_text(GH)
        (self.home / "bin/gh").chmod(0o755)
        (self.home / "newsletters").mkdir()
        (self.home / "notes/a").mkdir(parents=True)
        items = {}
        for url, age in ((OLD, 60), (NEW, 1), (COVERED, 60)):
            published, name = str(date.today() - timedelta(days=age)), url.rsplit("/", 1)[1]
            items[url] = {"url": url, "title": name, "source": "a", "kind": "post", "status": "pending",
                          "published": published, "file": f"items/a/{name}.md"}
            (self.home / f"notes/a/{name}.md").write_text(
                f'---\ntitle: "{name}"\nurl: {url}\nsource: a\npublished: {published}\nsignal: 4\n---\n\nGist.\n')
        items[COVERED]["newsletter"] = "newsletter-2026-01-01"
        (self.home / "state.json").write_text(json.dumps({"items": items}))

    def publish(self, name):
        (self.home / "newsletters" / name).write_text(f"# Title\n\n[old]({OLD}) [covered]({COVERED})\n")
        env = os.environ | {"AI_TRENDS_HOME": str(self.home), "AI_TRENDS_REPO": "o/r", "GH_LOG": str(self.home / "gh.log"),
                            "PATH": f"{self.home / 'bin'}:{os.environ['PATH']}"}
        result = subprocess.run([SCRIPT, "publish", self.home / "newsletters" / name], env=env, capture_output=True, text=True)
        log = self.home / "gh.log"
        state = json.loads((self.home / "state.json").read_text())["items"]
        return result.returncode, log.read_text().split() if log.exists() else [], {u: i.get("newsletter") for u, i in state.items()}

    def test_special_issue_marks_only_the_uncovered_items_it_links(self):
        for kind in ("breaking", "backfill"):
            with self.subTest(kind):
                self.setUp()
                tag = f"{kind}-2026-12-31"
                self.assertEqual(self.publish(f"{tag}.md"),
                                 (0, [tag], {OLD: tag, NEW: None, COVERED: "newsletter-2026-01-01"}))

    def test_weekly_issue_marks_every_recent_item(self):
        self.assertEqual(self.publish("2026-12-31.md"),
                         (0, ["newsletter-2026-12-31"], {OLD: None, NEW: "newsletter-2026-12-31", COVERED: "newsletter-2026-01-01"}))

    def test_unknown_kind_is_refused(self):
        self.assertEqual(self.publish("urgent-2026-12-31.md")[:2], (2, []))


if __name__ == "__main__":
    unittest.main()
