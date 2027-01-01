"""headlines, run as a command on a scratch registry, with a stand-in for curl that serves saved feeds."""

import json
import os
import shutil
import subprocess
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "ai-trend-tracker"
CURL = """#!/bin/sh
for url; do :; done
file="$FEEDS/$(basename "$url")"
[ -e "$file" ] && exec cat "$file"
echo "curl: (22) error: 503" >&2
exit 22
"""


def day(age):
    return datetime.now(timezone.utc) - timedelta(days=age)


class Headlines(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = Path(folder.name)
        for name in ("scripts", "bin", "feeds"):
            (self.home / name).mkdir()
        shutil.copy(SCRIPT, self.home / "scripts")
        (self.home / "bin/curl").write_text(CURL)
        (self.home / "bin/curl").chmod(0o755)

    def feed(self, name, *entries):
        items = "".join(f"<item><title>{title}</title><link>https://n.example/{slug}</link><description>{text}</description>"
                        f"<pubDate>{day(age).isoformat()}</pubDate></item>" for slug, title, text, age in entries)
        (self.home / "feeds" / name).write_text(f"<rss><channel>{items}</channel></rss>")

    def headlines(self, *outlets):
        registry = {"keywords": {"ai": ["claude", "ai"]}, "sources": [],
                    "outlets": [{"name": name.title(), "url": f"https://feeds.example/{name}"} for name in outlets]}
        (self.home / "sources.json").write_text(json.dumps(registry))
        env = os.environ | {"PATH": f"{self.home / 'bin'}:{os.environ['PATH']}", "FEEDS": str(self.home / "feeds")}
        result = subprocess.run([self.home / "scripts" / SCRIPT.name, "headlines"], env=env, capture_output=True, text=True)
        return result.returncode, [line.split("\t") for line in result.stdout.splitlines()[1:]], result.stderr

    def test_recent_headlines_about_ai_come_newest_first(self):
        self.feed("wire", ("leak", "Claude app leaks files", "", 3), ("phone", "A new phone", "It folds.", 1),
                  ("old", "Claude is down", "", 8))
        self.feed("daily", ("worm", "A worm spreads", "It steals the keys of AI tools.", 1))
        self.assertEqual(self.headlines("wire", "daily")[:2], (0, [
            [str(day(1).date()), "Daily", "A worm spreads", "https://n.example/worm"],
            [str(day(3).date()), "Wire", "Claude app leaks files", "https://n.example/leak"]]))

    def test_story_in_two_feeds_is_printed_once(self):
        for name in ("wire", "daily"):
            self.feed(name, ("leak", "Claude app leaks files", "", 1))
        self.assertEqual(len(self.headlines("wire", "daily")[1]), 1)

    def test_failed_outlet_is_named_and_the_others_are_read(self):
        self.feed("wire", ("leak", "Claude app leaks files", "", 1))
        status, rows, errors = self.headlines("wire", "gone")
        self.assertEqual((status, len(rows)), (0, 1))
        self.assertIn("Gone", errors)

    def test_no_outlet_answering_is_a_failure(self):
        self.assertEqual(self.headlines("gone")[:2], (1, []))


if __name__ == "__main__":
    unittest.main()
