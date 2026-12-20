import os
import requests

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
    headers={"PRIVATE-TOKEN": token},
    json={"query": query},
    timeout=30,
)

response.raise_for_status()
data = response.json()

if "errors" in data:
    raise RuntimeError(data["errors"])

for task in data["data"]["project"]["workItems"]["nodes"\]:
    print("Title:", task["title"])
    print("Description:", task["description"])import os
import requests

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
    headers={"PRIVATE-TOKEN": token},
    json={"query": query},
    timeout=30,
)

response.raise_for_status()
data = response.json()

if "errors" in data:
    raise RuntimeError(data["errors"])

for task in data["data"]["project"]["workItems"]["nodes"\]:
    print("Title:", task["title"])
    print("Description:", task["description"])


data = response.json()
print(data)
