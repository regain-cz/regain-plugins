"""Refresh an existing private GitHub marketplace. Default to preview."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from build_chatgpt import ROOT, SERVICES, build


def run(*args, cwd=ROOT):
    return subprocess.check_output(args, cwd=cwd, text=True, encoding="utf-8").strip()


def refresh(repo, export):
    index = repo / "regain/.agents/plugins/marketplace.json"
    if any(f.is_symlink() for f in repo.rglob("*")):
        raise ValueError("Refusing links in distribution checkout")
    market = json.loads(index.read_bytes())
    bindings = {}
    for entry in market["plugins"]:
        name = entry["name"]
        if name not in {"regain-" + k for k in SERVICES}:
            continue
        if entry["source"] != {"source": "local", "path": "./plugins/" + name} or name[7:] in bindings:
            raise ValueError("Unexpected or duplicate marketplace source")
        directory = repo / "regain/plugins" / name
        apps = json.loads((directory / ".app.json").read_bytes())["apps"]
        if set(apps) != {name} or apps[name].get("required") is not True:
            raise ValueError("Check app binding")
        bindings[name[7:]] = apps[name]["id"]
    build(bindings, export)
    for service in bindings:
        name = "regain-" + service
        src = export / "catalog/plugins" / name
        dest = repo / "regain/plugins" / name
        for old in dest.rglob("*"):
            if old.is_file() and not (src / old.relative_to(dest)).is_file():
                raise ValueError(f"Review removed or unmanaged file {old.relative_to(repo)}")
        for f in src.rglob("*"):
            if f.is_file():
                target = dest / f.relative_to(src)
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(f.read_bytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository")
    parser.add_argument("--push", action="store_true")
    args = parser.parse_args()
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", args.repository) or args.repository.startswith("-"):
        parser.error("Use owner/repo")
    if run("gh", "repo", "view", args.repository, "--json", "visibility", "--jq", ".visibility") != "PRIVATE":
        parser.error("Target must be private")
    revision = run("git", "rev-parse", "HEAD")
    if run("git", "status", "--porcelain") or run("git", "ls-remote", "origin", "refs/heads/main").split()[0] != revision:
        parser.error("Use a clean checkout of the published main revision")
    subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "scripts", "-p", "test_chatgpt.py"], cwd=ROOT, check=True)
    with tempfile.TemporaryDirectory() as tmp:
        repo = Path(tmp) / "target"
        run("git", "clone", "--depth=1", "--branch", "main",
            f"https://github.com/{args.repository}.git", str(repo))
        refresh(repo, Path(tmp) / "export")
        run("git", "add", "--", "regain/plugins", cwd=repo)
        changes = run("git", "diff", "--cached", "--stat", cwd=repo)
        print(changes or "Already up to date")
        if changes and args.push:
            spec = repo / "docs/BUSINESS_SPEC.md"
            with spec.open("ab") as out:
                out.write(f"\nRegain Plugins Â· verified package build from {revision}\n".encode())
            run("git", "add", "docs/BUSINESS_SPEC.md", cwd=repo)
            run("git", "diff", "--cached", "--check", cwd=repo)
            run("git", "-c", "user.name=" + run("git", "config", "user.name"),
                "-c", "user.email=" + run("git", "config", "user.email"),
                "commit", "-m", "Update Regain web plugins from " + revision[:10], cwd=repo)
            run("git", "push", "origin", "HEAD:main", cwd=repo)


if __name__ == "__main__":
    main()
