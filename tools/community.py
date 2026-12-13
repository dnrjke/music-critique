"""Maintainer tool. Preview by default. Requires authenticated GitHub CLI for --apply."""
import argparse
import json
import subprocess
from pathlib import Path

REPO = "dnrjke/music-critique"
TITLE = "Share your music reviews"
TOPICS = ["music-criticism", "music-analysis", "music-review", "close-listening",
          "audio-understanding", "agent-skills", "codex", "openai", "generative-ai", "music"]
BODY = (Path(__file__).resolve().parents[1] / "docs" / "discussion.md").read_text(encoding="utf-8")


def gh(*args):
    return subprocess.check_output(["gh", *args], encoding="utf-8").strip()


def graphql(query, **values):
    args = ["api", "graphql", "-f", "query=" + query]
    for key, value in values.items():
        args.extend(["-f", f"{key}={value}"])
    result = json.loads(gh(*args))
    if result.get("errors"):
        raise RuntimeError(result["errors"])
    return result["data"]


def configure():
    info = json.loads(gh("api", "repos/" + REPO))
    if info["full_name"] != REPO or not info["permissions"]["admin"]:
        raise SystemExit("Repository administrator access required.")
    missing = sorted(set(TOPICS) - set(info["topics"]))
    if len(info["topics"]) + len(missing) > 20:
        raise SystemExit("Adding topics would exceed 20. Existing topics preserved.")
    args = ["repo", "edit", REPO, "--enable-discussions"]
    for topic in missing:
        args.extend(["--add-topic", topic])
    if missing or not info["has_discussions"]:
        gh(*args)
    current = json.loads(gh("api", "repos/" + REPO))
    if not current["has_discussions"] or not set(TOPICS).issubset(current["topics"]):
        raise SystemExit("Settings not yet confirmed. Retry after GitHub refreshes.")
    variables = {}
    while True:
        repo = graphql('''query($after:String){
          repository(owner:"dnrjke",name:"music-critique"){
            id discussionCategories(first:25){nodes{id slug}}
            discussions(first:100,after:$after){
              nodes{title url} pageInfo{hasNextPage endCursor}
            }
          }
        }''', **variables)["repository"]
        page = repo["discussions"]
        for discussion in page["nodes"]:
            if discussion["title"].casefold() == TITLE.casefold():
                return discussion["url"]
        if not page["pageInfo"]["hasNextPage"]:
            break
        variables["after"] = page["pageInfo"]["endCursor"]
    categories = {c["slug"]: c["id"] for c in repo["discussionCategories"]["nodes"]}
    category = categories.get("show-and-tell") or categories.get("general")
    if not category:
        raise SystemExit("Enable a Show and tell or General discussion category first.")
    data = graphql('''mutation($repo:ID!,$category:ID!,$title:String!,$body:String!){
      createDiscussion(input:{repositoryId:$repo,categoryId:$category,title:$title,body:$body}){
        discussion{url}
      }
    }''', repo=repo["id"], category=category, title=TITLE, body=BODY)
    return data["createDiscussion"]["discussion"]["url"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    if parser.parse_args().apply:
        print(configure())
    else:
        print(REPO, ", ".join(TOPICS), TITLE, BODY, sep="\n")
