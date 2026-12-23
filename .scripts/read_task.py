
import os
import requests
from markdown_it import MarkdownIt
from bs4 import BeautifulSoup
from markdownify import markdownify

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
    tag.decompose() # remove all images - to be pull at end of news post

aTags = soup.find_all('a')
for tag in aTags:
    if tag.has_attr("href") and "uploads" in tag["href"] and "http" not in tag["href"]:
        pageLinks.append(tag["href"])
        tag.decompose() # only remove attachment links - to be put at end of news post

dw = markdownify(str(soup), heading_style='ATX')