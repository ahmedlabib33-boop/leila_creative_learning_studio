import argparse
import base64
import hashlib
import json
import os
import time
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
STATE_FILE = ROOT / ".github_api_sync_state.json"
DEFAULT_REPO = "ahmedlabib33-boop/leila_creative_learning_studio"
DEFAULT_BRANCH = "main"

EXCLUDED_DIRS = {
    ".git",
    "__pycache__",
    ".pytest_cache",
    ".streamlit_cache",
    ".venv",
    "venv",
    "env",
}

EXCLUDED_PREFIXES = {
    "exports/",
    "outputs/",
}

EXCLUDED_NAMES = {
    ".env",
    ".github_api_sync_state.json",
}

EXCLUDED_SUFFIXES = {
    ".pyc",
    ".pyo",
    ".log",
    ".db",
    ".sqlite",
    ".sqlite3",
}


def relpath(path):
    return path.relative_to(ROOT).as_posix()


def should_sync(path):
    relative = relpath(path)
    parts = set(path.relative_to(ROOT).parts)
    if parts & EXCLUDED_DIRS:
        return False
    if path.name in EXCLUDED_NAMES:
        return False
    if path.suffix.lower() in EXCLUDED_SUFFIXES:
        return False
    if any(relative.startswith(prefix) for prefix in EXCLUDED_PREFIXES):
        return False
    return path.is_file()


def iter_files():
    for path in ROOT.rglob("*"):
        if should_sync(path):
            yield path


def file_hash(path):
    h = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_state():
    if STATE_FILE.exists():
        try:
            return json.loads(STATE_FILE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return {}
    return {}


def save_state(state):
    STATE_FILE.write_text(json.dumps(state, indent=2, sort_keys=True), encoding="utf-8")


def api_request(method, url, token, payload=None):
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "leila-creative-learning-studio-sync",
    }
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    request = Request(url, data=data, headers=headers, method=method)
    try:
        with urlopen(request, timeout=60) as response:
            body = response.read().decode("utf-8")
            return json.loads(body) if body else {}
    except HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        if exc.code == 404:
            return None
        if exc.code == 401:
            raise RuntimeError(
                "GitHub rejected the token: 401 Bad credentials. "
                "Regenerate the token, copy it once, and make sure it has repository contents read/write permission."
            ) from exc
        raise RuntimeError(f"GitHub API error {exc.code}: {body}") from exc


def validate_token(repo, token):
    data = api_request("GET", "https://api.github.com/user", token)
    login = data.get("login", "unknown")
    repo_data = api_request("GET", f"https://api.github.com/repos/{repo}", token)
    if not repo_data:
        raise RuntimeError(f"Repository not found or token has no access: {repo}")
    permissions = repo_data.get("permissions", {})
    if not permissions.get("push"):
        raise RuntimeError(
            f"Token is valid for @{login}, but it does not have write access to {repo}. "
            "For a classic token, enable repo/public_repo. For a fine-grained token, set Contents: Read and write."
        )
    print(f"Token accepted for @{login}. Repository write access confirmed.")


def get_remote_sha(repo, branch, path, token):
    encoded_path = "/".join(part.replace("#", "%23").replace("?", "%3F") for part in path.split("/"))
    url = f"https://api.github.com/repos/{repo}/contents/{encoded_path}?ref={branch}"
    data = api_request("GET", url, token)
    if not data:
        return None
    return data.get("sha")


def get_branch_ref(repo, branch, token):
    url = f"https://api.github.com/repos/{repo}/git/ref/heads/{branch}"
    return api_request("GET", url, token)


def get_commit(repo, commit_sha, token):
    return api_request("GET", f"https://api.github.com/repos/{repo}/git/commits/{commit_sha}", token)


def create_blob(repo, token, path):
    payload = {
        "content": base64.b64encode(path.read_bytes()).decode("ascii"),
        "encoding": "base64",
    }
    data = api_request("POST", f"https://api.github.com/repos/{repo}/git/blobs", token, payload)
    return data["sha"]


def create_tree(repo, token, entries, base_tree=None):
    payload = {"tree": entries}
    if base_tree:
        payload["base_tree"] = base_tree
    data = api_request("POST", f"https://api.github.com/repos/{repo}/git/trees", token, payload)
    return data["sha"]


def create_commit(repo, token, message, tree_sha, parents):
    payload = {
        "message": message,
        "tree": tree_sha,
        "parents": parents,
    }
    data = api_request("POST", f"https://api.github.com/repos/{repo}/git/commits", token, payload)
    return data["sha"]


def update_branch_ref(repo, branch, token, commit_sha, exists):
    if exists:
        payload = {"sha": commit_sha, "force": False}
        return api_request("PATCH", f"https://api.github.com/repos/{repo}/git/refs/heads/{branch}", token, payload)
    payload = {"ref": f"refs/heads/{branch}", "sha": commit_sha}
    return api_request("POST", f"https://api.github.com/repos/{repo}/git/refs", token, payload)


def batch_upload_files(repo, branch, token, paths, message):
    ref = get_branch_ref(repo, branch, token)
    ref_exists = bool(ref)
    parent_sha = ref["object"]["sha"] if ref else None
    base_tree = None
    parents = []
    if parent_sha:
        commit = get_commit(repo, parent_sha, token)
        base_tree = commit["tree"]["sha"]
        parents = [parent_sha]

    entries = []
    for path in paths:
        entries.append(
            {
                "path": relpath(path),
                "mode": "100644",
                "type": "blob",
                "sha": create_blob(repo, token, path),
            }
        )
    tree_sha = create_tree(repo, token, entries, base_tree=base_tree)
    commit_sha = create_commit(repo, token, message, tree_sha, parents)
    update_branch_ref(repo, branch, token, commit_sha, ref_exists)
    return commit_sha


def upload_file(repo, branch, path, token, message):
    relative = relpath(path)
    sha = get_remote_sha(repo, branch, relative, token)
    content = base64.b64encode(path.read_bytes()).decode("ascii")
    payload = {
        "message": message,
        "content": content,
        "branch": branch,
    }
    if sha:
        payload["sha"] = sha
    url = f"https://api.github.com/repos/{repo}/contents/{relative}"
    api_request("PUT", url, token, payload)
    return "updated" if sha else "created"


def scan_changed(state):
    changed = []
    current = {}
    for path in iter_files():
        relative = relpath(path)
        digest = file_hash(path)
        current[relative] = digest
        if state.get(relative) != digest:
            changed.append(path)
    removed = sorted(set(state) - set(current))
    return changed, removed, current


def sync_once(repo, branch, token, dry_run=False):
    state = load_state()
    changed, removed, current = scan_changed(state)
    if not changed and not removed:
        print("No local changes to sync.")
        return 0

    print(f"Files changed: {len(changed)}")
    for path in changed:
        relative = relpath(path)
        print(f" - {relative}")

    if removed:
        print("Removed locally, not deleted remotely by default:")
        for relative in removed:
            print(f" - {relative}")

    if not dry_run:
        commit_sha = batch_upload_files(
            repo,
            branch,
            token,
            changed,
            f"Auto sync {len(changed)} file(s) from local Leila Creative Learning Studio",
        )
        print(f"GitHub commit created through API: {commit_sha}")
        save_state(current)
    return len(changed)


def watch(repo, branch, token, interval):
    print(f"Watching {ROOT}")
    print(f"Target repo: {repo} ({branch})")
    print("Press Ctrl+C to stop.")
    while True:
        try:
            sync_once(repo, branch, token)
        except Exception as exc:
            print(f"Sync failed: {exc}")
        time.sleep(interval)


def main():
    parser = argparse.ArgumentParser(description="Sync this project to GitHub through the GitHub REST API without git.")
    parser.add_argument("--repo", default=os.getenv("GITHUB_REPO", DEFAULT_REPO))
    parser.add_argument("--branch", default=os.getenv("GITHUB_BRANCH", DEFAULT_BRANCH))
    parser.add_argument("--token", default=os.getenv("GITHUB_TOKEN"))
    parser.add_argument("--watch", action="store_true")
    parser.add_argument("--interval", type=int, default=int(os.getenv("GITHUB_SYNC_INTERVAL", "30")))
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    if args.token:
        args.token = args.token.strip()

    if not args.token and not args.dry_run:
        raise SystemExit(
            "Missing GITHUB_TOKEN. Create a GitHub token with repo contents permission, then run:\n"
            '$env:GITHUB_TOKEN="YOUR_TOKEN"\n'
            "python scripts\\github_api_sync.py --watch"
        )

    if args.token and not args.dry_run:
        validate_token(args.repo, args.token)

    if args.watch:
        watch(args.repo, args.branch, args.token, args.interval)
    else:
        sync_once(args.repo, args.branch, args.token, args.dry_run)


if __name__ == "__main__":
    main()
