
import os
import requests
from markdown_it import MarkdownIt
from bs4 import BeautifulSoup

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

html = MarkdownIt().render(mdtxt)

soup = BeautifulSoup(html, 'html.parser')
print(soup)

imgLinks = list()
pageLinks = list()

imgTags = soup.find_all('img')
for tag in imgTags:
    if tag.has_attr("src"):
        imgLinks.append(tag["src"])
    tag.decompose()

aTags = soup.find_all('a')
for tag in aTags:
    if tag.has_attr("src") and "uploads" in tag["src"] and "http" not in tag["src"]:
        pageLinks.append(tag["src"])
        tag.decompose()