"""What fetch takes from X and Bluesky, run against a stand-in for their APIs.

Run them with: python3 -m unittest discover tests
"""

import contextlib
import importlib.machinery
import importlib.util
import io
import json
import shutil
import sys
import tempfile
import unittest
from datetime import timedelta
from pathlib import Path
from unittest import mock
from urllib.parse import parse_qs, urlsplit

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "ai-trend-tracker"
RULE = "My agent moved the rule from its prompt into a lint rule"  # on topic, and long enough to count


class FetchConversations(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.home = Path(folder.name)
        (self.home / "scripts").mkdir()
        shutil.copy(SCRIPT, self.home / "scripts")
        self.follow({"ana": [("x", "Ana")], "bo": [("x", "bo")]})
        loader = importlib.machinery.SourceFileLoader("tracker", str(self.home / "scripts" / SCRIPT.name))
        self.tracker = importlib.util.module_from_spec(importlib.util.spec_from_loader("tracker", loader))
        sys.modules["tracker"] = self.tracker
        loader.exec_module(self.tracker)
        now = self.tracker.NOW
        self.monday = (now - timedelta(days=now.weekday())).replace(hour=0, minute=0, second=0, microsecond=0)
        self.posts, self.troubles, self.pauses = {}, {}, []

    def follow(self, sources):
        registry = {"keywords": {"coding-agents": ["agent", "agents"], "ai": ["ai"]}, "sources": [
            {"name": name, "person": name.title(), "feeds": [{"kind": kind, "handle": handle} for kind, handle in accounts]}
            for name, accounts in sources.items()]}
        (self.home / "sources.json").write_text(json.dumps(registry))

    def post(self, id, handle, text, days=-3, parent=None, quote=None, likes=0, replies=0, title=""):
        """A post made some days after this week's Monday, so before it by default. One with a title is an X article."""
        self.posts[id] = dict(id=id, handle=handle, text=text, at=self.monday + timedelta(days=days), parent=parent,
                              quote=quote, likes=likes, replies=replies, title=title)

    def fetch(self):
        output = io.StringIO()
        with mock.patch.object(self.tracker, "http_get", self.answer), \
                mock.patch.object(self.tracker.time, "sleep", self.pauses.append), \
                mock.patch.object(sys, "argv", ["ai-trend-tracker", "fetch"]), \
                contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
            status = self.tracker.main()
        return status, output.getvalue()

    def items(self):
        """Each cached item's title and text."""
        items = json.loads((self.home / "state.json").read_text())["items"].values()
        return {item["title"]: (self.home / item["file"]).read_text() for item in items if item["status"] == "pending"}

    # The stand-in

    def answer(self, url):
        path, query = urlsplit(url).path.split("/"), parse_qs(urlsplit(url).query)
        name = path[-1]
        handle = query["actor"][0] if "actor" in query else path[-2]
        trouble = self.troubles[handle].pop(0) if self.troubles.get(handle) else ""
        if trouble == "404":
            raise self.tracker.FetchError("the requested URL returned error: 404")
        if trouble == "empty page":
            return b'{"results": [], "cursor": {"bottom": "after"}}'
        if query.get("cursor") == ["after"]:  # going on from an empty page misses the posts that it lacked
            return b'{"results": []}'
        if name in ("statuses", "app.bsky.feed.getAuthorFeed"):
            mine = sorted((post for post in self.posts.values() if post["handle"].lower() == handle.lower()),
                          key=lambda post: post["at"], reverse=True)
            if name == "statuses":
                return json.dumps({"results": [self.x(post) for own in mine for post in [*self.above(own), own]],
                                   "cursor": {"bottom": "more"} if trouble == "more pages" else None}).encode()
            return json.dumps({"feed": [{"post": self.bluesky(own), "reply": {"parent": self.bluesky(self.posts.get(own["parent"]))}}
                                        for own in mine]}).encode()
        if name == "app.bsky.feed.getPostThread":
            return json.dumps({"thread": self.node(self.posts[query["uri"][0]], above=True)}).encode()
        post = self.posts[name]
        return json.dumps({"thread": [self.x(each, whole=True) for each in [*self.above(post), post]],
                           "status": self.x(post, whole=True),
                           "replies": [self.x(each, whole=True) for each in self.below(post)]}).encode()

    def above(self, post):
        parent = self.posts.get(post["parent"])
        return [*self.above(parent), parent] if parent else []

    def below(self, post):
        answers = [each for each in self.posts.values() if each["parent"] == post["id"]]
        return answers + [each for answer in answers for each in self.below(answer)]

    def x(self, post, whole=False):
        parent = self.posts.get(post["parent"])
        blocks = [{"type": "unstyled", "text": post["text"]}, {"type": "atomic", "text": " ", "entityRanges": [{"key": 0}]}]
        code = [{"key": "0", "value": {"type": "MARKDOWN", "data": {"markdown": "```\nShow me that it fails\n```"}}}]
        article = {"title": post["title"], "preview_text": post["text"][:10],
                   "content": {"blocks": blocks, "entityMap": code} if whole else {"blocks": [], "entityMap": []}}
        return {"id": post["id"], "url": f"https://x.com/{post['handle']}/status/{post['id']}", "article": article if post["title"] else None,
                "text": "https://x.com/i/article/1" if post["title"] else post["text"],
                "author": {"screen_name": post["handle"], "name": post["handle"].title()},
                "likes": post["likes"], "replies": post["replies"], "created_timestamp": post["at"].timestamp(),
                "replying_to": {"screen_name": parent["handle"], "status": parent["id"]} if parent else None,
                "quote": self.x(self.posts[post["quote"]]) if post["quote"] else None}

    def bluesky(self, post):
        if not post:
            return None
        record = {"text": post["text"], "createdAt": post["at"].isoformat()}
        if post["parent"]:
            record["reply"] = {"parent": {"uri": post["parent"]}}
        return {"uri": post["id"], "author": {"handle": post["handle"], "displayName": post["handle"].title()},
                "record": record, "likeCount": post["likes"], "replyCount": post["replies"]}

    def node(self, post, above=False):
        node = {"post": self.bluesky(post), "replies": [self.node(each) for each in self.posts.values() if each["parent"] == post["id"]]}
        if above and post["parent"]:
            node["parent"] = {"post": self.bluesky(self.posts[post["parent"]])}
        return node

    # The tests

    def test_a_followed_person_quoting_another_makes_an_item_with_both_and_the_best_replies(self):
        self.post("1", "Ana", 'whenever you correct your agent, tell it to "shift left"', days=-9, likes=17826, replies=3)
        self.post("2", "bo", "Shift left means moving a check earlier, so your agent sees it fail.\n\nA lint rule beats a line in AGENTS.md.",
                  quote="1", likes=3019, replies=1)
        self.post("3", "cleo", "@bo we moved ours from the prompt into a hook", parent="2", likes=8)
        self.post("4", "dan", "@bo so true, thanks for this", parent="2", likes=90)
        status, _ = self.fetch()
        self.assertEqual(status, 0)
        self.assertEqual(list(self.items()), ["Shift left means moving a check earlier, so your agent sees it fail."])
        text = self.items()["Shift left means moving a check earlier, so your agent sees it fail."]
        self.assertIn("- source: Bo (bo)\n- url: https://x.com/bo/status/2", text)
        self.assertIn("A lint rule beats a line in AGENTS.md.", text)
        self.assertIn('> whenever you correct your agent, tell it to "shift left"', text)
        self.assertIn("we moved ours from the prompt into a hook", text)
        self.assertNotIn("so true", text)

    def test_each_person_gets_the_two_most_answered_conversations_of_the_week_on_topic(self):
        self.post("1", "bo", f"{RULE}, third", replies=30)
        self.post("2", "bo", f"{RULE}, first", replies=50)
        self.post("3", "bo", f"{RULE}, second", replies=40)
        self.post("4", "bo", RULE.replace("agent", "barista"), replies=500)
        self.post("5", "bo", "My agents are at it again", replies=600)
        self.post("6", "bo", "This is the first time that I have seen one of these", quote="1", replies=700)
        for run in range(2):
            self.fetch()
            self.assertEqual(set(self.items()), {f"{RULE}, first", f"{RULE}, second"})

    def test_the_same_text_on_both_networks_is_one_conversation(self):
        self.follow({"bo": [("x", "bo"), ("bluesky", "bo.dev")]})
        self.post("1", "bo", RULE, replies=50)
        self.post("at://b/app.bsky.feed.post/2", "bo.dev", RULE, replies=40)
        self.post("at://b/app.bsky.feed.post/3", "bo.dev", f"{RULE}, second", replies=30)
        self.fetch()
        items = json.loads((self.home / "state.json").read_text())["items"]
        self.assertEqual(set(items), {"https://x.com/bo/status/1", "https://bsky.app/profile/bo.dev/post/3"})

    def test_a_post_that_the_blog_has_too_is_taken_only_once_another_followed_person_answers_it(self):
        (self.home / "state.json").write_text(json.dumps({"items": {"https://bo.dev/work": {
            "source": "bo", "kind": "post", "status": "digested", "title": "🔥 How to hand an agent bigger…"}}}))
        self.post("1", "bo", RULE, replies=50, title="How to hand an agent bigger work, and see it done")
        self.post("2", "bo", f"{RULE}, second", replies=40)
        self.post("3", "bo", f"{RULE}, third", replies=30)
        self.fetch()
        self.assertEqual(set(self.items()), {f"{RULE}, second", f"{RULE}, third"})
        self.post("4", "Ana", "Mine lose sight of the goal after an hour", parent="1")
        self.fetch()
        self.assertIn("How to hand an agent bigger work, and see it done", self.items())

    def test_a_conversation_waits_until_its_week_has_ended(self):
        self.post("1", "bo", f"{RULE} this week", days=0, replies=50)
        self.post("2", "bo", f"{RULE} last week", days=-0.01, replies=5)
        self.fetch()
        self.assertEqual(list(self.items()), [f"{RULE} last week"])

    def test_a_quip_does_not_make_a_conversation_of_two_followed_people(self):
        self.post("1", "Ana", RULE, days=-9, replies=3)
        self.post("2", "bo", "Yes!", quote="1", replies=50)
        self.fetch()
        self.assertEqual(self.items(), {})

    def test_two_followed_people_in_a_strangers_conversation_make_one_item(self):
        self.follow({"ana": [("bluesky", "ana.dev")], "bo": [("bluesky", "bo.dev")]})
        self.post("at://c/app.bsky.feed.post/1", "cleo.dev", "Hot take.\nAre skills still needed at all?", replies=2)
        self.post("at://a/app.bsky.feed.post/2", "ana.dev", "Whoever says no does not use agents for much", parent="at://c/app.bsky.feed.post/1")
        self.post("at://b/app.bsky.feed.post/3", "bo.dev", "They steer it away from what it does by default", parent="at://c/app.bsky.feed.post/1")
        self.fetch()
        self.assertEqual(list(self.items()), ["Re @cleo.dev: Are skills still needed at all?"])
        text = self.items()["Re @cleo.dev: Are skills still needed at all?"]
        self.assertIn("## @ana.dev (Ana.Dev, followed) to @cleo.dev\n", text)
        self.assertIn("https://bsky.app/profile/bo.dev/post/3\n\nThey steer it away from what it does by default", text)

    def test_an_x_article_comes_whole_but_a_quoted_one_only_with_its_title_and_opening(self):
        self.post("1", "cleo", "Prompts are not where rules belong, and here is why.", title="Rules that agents keep")
        self.post("2", "bo", "An agent needs a goal, and a check that it can see fail.", quote="1", replies=5,
                  title="How to hand an agent bigger work")
        self.fetch()
        text = self.items()["How to hand an agent bigger work"]
        self.assertIn("Article: How to hand an agent bigger work\n\nAn agent needs a goal, and a check that it can see fail.", text)
        self.assertIn("```\nShow me that it fails\n```", text)
        self.assertIn("> Article: Rules that agents keep\n> \n> Prompts ar…", text)

    def test_an_account_that_fails_or_gives_an_empty_page_is_read_again_later(self):
        self.post("1", "bo", RULE, replies=5)
        self.troubles["bo"] = ["404", "404", "404", "404", "empty page"]
        status, output = self.fetch()
        self.assertEqual((status, list(self.items())), (0, [RULE]))
        self.assertIn(60, self.pauses)
        self.assertIn("read 2 of 2 accounts", output)

    def test_an_account_that_fails_halfway_says_how_far_back_it_was_read(self):
        self.post("1", "bo", RULE, days=-300)
        self.post("2", "bo", f"{RULE}, new", days=-2, replies=5)
        self.troubles["bo"] = ["more pages"] + ["404"] * 1000
        status, output = self.fetch()
        self.assertEqual((status, list(self.items())), (0, [f"{RULE}, new"]))
        self.assertIn(f"X account bo: read back to {(self.monday - timedelta(days=2)).date()} only", output)

    def test_a_network_that_cannot_be_read_fails_the_fetch_after_the_rest_is_done(self):
        self.follow({"ana": [("bluesky", "ana.dev")], "bo": [("x", "bo")]})
        self.post("at://a/app.bsky.feed.post/1", "ana.dev", RULE, replies=5)
        self.troubles["bo"] = ["404"] * 1000
        status, output = self.fetch()
        self.assertEqual((status, list(self.items())), (3, [RULE]))
        self.assertIn("X account bo: the requested URL returned error: 404", output)


if __name__ == "__main__":
    unittest.main()
