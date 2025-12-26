import requests
import urllib.parse
import re


def analyze_repo(repo_url: str):
    """Accept many GitHub URL forms and return repo metadata from GitHub API.

    Supported inputs:
    - https://github.com/owner/repo
    - https://github.com/owner/repo/ (with extras like /tree/main)
    - git@github.com:owner/repo.git
    - github.com/owner/repo
    """
    if not repo_url:
        return {"error": "No repository URL provided"}

    repo = repo_url.strip()

    # Convert SSH form git@github.com:owner/repo.git -> https://github.com/owner/repo
    if repo.startswith("git@github.com:"):
        repo = repo.replace("git@github.com:", "https://github.com/")

    # Ensure scheme exists for parsing
    if repo.startswith("github.com"):
        repo = "https://" + repo
    if not re.match(r'^https?://', repo):
        # Not an http url; fail fast
        return {"error": "Invalid GitHub URL"}

    parsed = urllib.parse.urlparse(repo)
    if "github.com" not in parsed.netloc:
        return {"error": "Invalid GitHub URL"}

    # Extract owner and repo name (ignore extra path parts)
    parts = [p for p in parsed.path.split("/") if p]
    if len(parts) < 2:
        return {"error": "Invalid GitHub repository path"}

    owner, repo_name = parts[0], parts[1]
    # strip .git suffix if present
    repo_name = repo_name[:-4] if repo_name.endswith('.git') else repo_name

    api_url = f"https://api.github.com/repos/{owner}/{repo_name}"

    headers = {"Accept": "application/vnd.github.v3+json", "User-Agent": "tech-stack-pro-analyzer"}
    try:
        res = requests.get(api_url, headers=headers, timeout=10)
    except requests.RequestException as e:
        return {"error": "Network error contacting GitHub API", "details": str(e)}

    if res.status_code == 404:
        return {"error": "Repository not found"}
    if res.status_code != 200:
        # surface API error details when possible
        try:
            info = res.json()
        except Exception:
            info = {"status_text": res.text}
        return {"error": "GitHub API error", "status_code": res.status_code, "details": info}

    data = res.json()
    return {
        "name": data.get("full_name") or data.get("name"),
        "description": data.get("description"),
        "stars": data.get("stargazers_count", 0),
        "language": data.get("language"),
        "forks": data.get("forks_count", 0),
        "url": data.get("html_url")
    }
