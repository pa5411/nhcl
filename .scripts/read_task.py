
import os
import requests
from markdown_it import MarkdownIt

token = os.environ["GITLAB_TOKEN"]

query = """
query {
  project(fullPath: "north-harrow-community-library-group/nhcl-website") {
    workItems(iids: ["1"]) {
      nodes {
        title
        description
      }
    }
  }
}
"""

response = requests.post(
    "https://gitlab.com/api/graphql",
    headers={"Authorization": f"Bearer {token}"},
    json={"query": query},
    timeout=30,
)

response.raise_for_status()
data = response.json()

if "errors" in data:
    raise RuntimeError(data["errors"])

print(data)
for task in data["data"]["project"]["workItems"]["nodes"]:
    mdtxt = task["description"]
    print("Title:", task["title"])
    print("Description:", task["description"])

md = MarkdownIt('zero')
for token in md.parse(mdtxt):
    print(token)
    print()