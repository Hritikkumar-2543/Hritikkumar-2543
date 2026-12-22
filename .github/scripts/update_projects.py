
import json
import os
import urllib.request

USERNAME = "Hritikkumar-2543"
README = "README.md"

url = f"https://api.github.com/users/{USERNAME}/repos?per_page=100&sort=updated"

headers = {
    "Accept": "application/vnd.github+json",
    "User-Agent": USERNAME
}

token = os.environ.get("GITHUB_TOKEN")
if token:
    headers["Authorization"] = f"Bearer {token}"

repos = []
page = 1

while True:
    request = urllib.request.Request(
        f"{url}&page={page}",
        headers=headers
    )

    with urllib.request.urlopen(request) as response:
        data = json.loads(response.read().decode())

    if not data:
        break

    repos.extend(data)
    page += 1

repos = [
    repo for repo in repos
    if not repo["fork"] and not repo["archived"]
]

projects = []

for repo in repos:
    name = repo["name"]
    description = repo["description"] or "No description provided."
    language = repo["language"] or "Not specified"
    link = repo["html_url"]

    projects.append(
        f"### 🚀 [{name}]({link})\n"
        f"{description}\n\n"
        f"**Language:** `{language}` · "
        f"⭐ {repo['stargazers_count']} · "
        f"🍴 {repo['forks_count']}\n"
    )

if not projects:
    projects.append("No public projects found yet.")

project_content = "\n".join(projects)

with open(README, "r", encoding="utf-8") as file:
    readme = file.read()

start = "<!-- PROJECTS:START -->"
end = "<!-- PROJECTS:END -->"

if start not in readme or end not in readme:
    raise ValueError("Project markers are missing from README.md")

before, remainder = readme.split(start, 1)
_, after = remainder.split(end, 1)

updated_readme = (
    before + start + "\n\n" +
    project_content + "\n" +
    end + after
)

with open(README, "w", encoding="utf-8") as file:
    file.write(updated_readme)

print(f"Updated {len(repos)} public repositories.")
