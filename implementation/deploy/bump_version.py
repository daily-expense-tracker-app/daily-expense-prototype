"""Double-click (or `npm run bump-version` in app/) to move to the next patch version after a release.

package_and_deploy.py calls this as its last step; run it by hand when a release stopped before that
(e.g. the Docker Hub push failed and the image was pushed manually).

Bumps the patch version (1.0.1 -> 1.0.2) everywhere it is written (BUMP_FILES, app/package.json and
package-lock.json), adds an empty "## [1.0.2] - <today>" block on top of CHANGELOG.md, commits only those
files as "Increase version to 1.0.2" and pushes main, so the next changes land in the new version.

Run by hand, it first checks that the repo is on main and that the current version is released (has its git
tag), so an unreleased version is never skipped. `--no-pause` skips the "Press Enter" at the end.
"""
import datetime
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))  # double-click may start in another folder
ROOT = os.path.join(HERE, "..", "..")
IMPL = os.path.join(HERE, "..")

# default versions outside package.json (paths from implementation/): file -> patterns; group 1 is the text before the version
BUMP_FILES = {
    "deploy/docker-compose.yml": [r"(APP_VERSION:-)[\w.-]+"],
    "deploy/Dockerfile": [r"(APP_VERSION=)[\w.-]+", r"(expense-tracker:)[\w.-]+"],
    "deploy/README.md": [r"(\(default `)[\w.-]+(?=`\))"],
}


def current_version():
    with open(os.path.join(IMPL, "app", "package.json"), encoding="utf-8") as f:
        return json.load(f)["version"]


def git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)


def bump(version):
    """version -> next patch: write, commit only the bumped files, push main. Returns an exit code."""
    major, minor, patch = version.split(".")
    new = f"{major}.{minor}.{int(patch) + 1}"
    print(f"\n=== bump version to {new} ===\n", flush=True)
    # package.json and package-lock.json (both of its root "version" fields)
    if subprocess.call(f"npm version {new} --no-git-tag-version", cwd=os.path.join(IMPL, "app"), shell=True) != 0:
        print("npm version failed, nothing was committed.")
        return 1
    for path, patterns in BUMP_FILES.items():
        full = os.path.join(IMPL, path)
        with open(full, encoding="utf-8", newline="") as f:
            text = f.read()
        for pattern in patterns:
            text = re.sub(pattern, lambda m: m.group(1) + new, text)
        with open(full, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    # new empty block on top: the next changes are written under it (see CLAUDE.md)
    changelog = os.path.join(IMPL, "CHANGELOG.md")
    with open(changelog, encoding="utf-8", newline="") as f:
        text = f.read()
    text = text.replace("## [", f"## [{new}] - {datetime.date.today().isoformat()}\n\n## [", 1)
    with open(changelog, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    files = ["implementation/app/package.json", "implementation/app/package-lock.json", "implementation/CHANGELOG.md"]
    files += [f"implementation/{path}" for path in BUMP_FILES]
    # commit only the bumped files: other uncommitted work stays as it is
    if git("commit", "-m", f"Increase version to {new}", "--", *files).returncode != 0:
        print("Commit failed.")
        return 1
    print("\n=== git push origin main ===\n", flush=True)
    if subprocess.call(["git", "push", "origin", "main"], cwd=ROOT) != 0:
        print("Git push failed: the bump is committed locally only.")
        return 1
    print(f"\nDone: now working on {new}.")
    return 0


def main():
    version = current_version()
    if "SNAPSHOT" in version:
        print(f"{version} is a snapshot: snapshots are never bumped.")
        return 1
    if git("branch", "--show-current").stdout.strip() != "main":
        print("Not on main, nothing was done.")
        return 1
    if not git("rev-parse", "--verify", "--quiet", f"refs/tags/{version}").stdout.strip():
        print(f"{version} has no git tag, so it isn't released yet: nothing was done.")
        return 1
    return bump(version)


if __name__ == "__main__":
    code = main()
    if "--no-pause" not in sys.argv:
        input("\nPress Enter to close...")  # keep the window open after a double-click
    sys.exit(code)
