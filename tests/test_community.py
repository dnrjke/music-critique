"""Exercise the maintainer command entirely offline."""
import json
import unittest
from unittest.mock import patch
from tools import community


class CommunityTests(unittest.TestCase):
    def test_preserve_topics_and_find_previous_thread(self):
        existing = {"full_name": community.REPO, "permissions": {"admin": True},
                    "topics": ["existing"], "has_discussions": False}
        updated = dict(existing, topics=existing["topics"] + community.TOPICS, has_discussions=True)
        first = {"nodes": [], "pageInfo": {"hasNextPage": True, "endCursor": "next"}}
        second = {"nodes": [{"title": community.TITLE, "url": "existing-thread"}]}
        with patch.object(community, "gh", side_effect=[json.dumps(existing), "", json.dumps(updated)]) as gh, \
             patch.object(community, "graphql", side_effect=[
                 {"repository": {"discussions": p}} for p in [first, second]
             ]) as query:
            self.assertEqual(community.configure(), "existing-thread")
            self.assertEqual(query.call_count, 2)
            self.assertEqual(query.call_args.kwargs["after"], "next")
            edit = gh.call_args_list[1].args
            self.assertEqual(edit.count("--add-topic"), len(community.TOPICS))
            self.assertNotIn("--remove-topic", edit)

    def test_create_once(self):
        info = {"full_name": community.REPO, "permissions": {"admin": True},
                "topics": community.TOPICS, "has_discussions": True}
        repo = {"id": "r", "discussionCategories": {"nodes": [{"slug": "general", "id": "g"}]},
                "discussions": {"nodes": [], "pageInfo": {"hasNextPage": False}}}
        with patch.object(community, "gh", return_value=json.dumps(info)), \
             patch.object(community, "graphql", side_effect=[
                 {"repository": repo}, {"createDiscussion": {"discussion": {"url": "new"}}}
             ]) as query:
            self.assertEqual(community.configure(), "new")
            self.assertEqual(query.call_args.kwargs["category"], "g")
            self.assertEqual(query.call_args.kwargs["title"], community.TITLE)
