"""Puts what the course page needs into the folder handin/: uv run python handin.py

The page takes at most 20 files. It does not take files without an ending, files that begin
with a dot, or uv.lock. So this script copies them under other names, and joins the Python
files of your service into three texts. It takes only files that Git knows. Commit first.
"""

import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

TWINS = {
    "README.md": "README.md",
    "pyproject.toml": "pyproject.toml",
    "compose.yaml": "compose.yaml",
    "Dockerfile": "Dockerfile.txt",
    ".dockerignore": "dockerignore.txt",
    ".env.example": "env-example.txt",
}
EVIDENCE = ["start", "worker", "stream", "checks"]
OUT = Path("handin")


def git(*words: str) -> list[str]:
    done = subprocess.run(["git", "-c", "core.quotepath=off", *words], check=False, capture_output=True, text=True, encoding="utf-8")
    if done.returncode:
        sys.exit("Git says: " + done.stderr.strip())
    return done.stdout.splitlines()


def join(names: list[str]) -> str:
    """Each file begins with a line that says its name."""
    return "\n".join(f"#### FILE {name}\n{Path(name).read_text(encoding='utf-8').rstrip()}\n" for name in names)


def main() -> None:
    if not Path("pyproject.toml").is_file():
        sys.exit("Run this in the main folder of your project, where pyproject.toml is.")
    known = [name for name in git("ls-files") if not name.startswith("handin/") and Path(name).is_file()]
    open_changes = [line for line in git("status", "--porcelain") if "handin" not in line]
    if open_changes:
        print("Not committed yet, so perhaps not in the hand-in:", *open_changes, sep="\n  ")

    shutil.rmtree(OUT, ignore_errors=True)
    (OUT / "evidence").mkdir(parents=True)
    texts = {"files.txt": "\n".join(known) + "\n"}
    missing = []
    for name, twin in TWINS.items():
        if name in known:
            texts[twin] = Path(name).read_text(encoding="utf-8")
        else:
            missing.append(name)
    if "uv.lock" in known:
        packages = tomllib.loads(Path("uv.lock").read_text(encoding="utf-8"))["package"]
        texts["uv-lock.txt"] = "".join(f"{one['name']}=={one.get('version', '')}\n" for one in packages)
    else:
        missing.append("uv.lock")
    flows = [name for name in known if name.startswith(".github/workflows/") and name.endswith((".yml", ".yaml"))]
    if flows:
        texts["workflow.txt"] = join(flows)
    else:
        missing.append(".github/workflows/checks.yml")

    code = [name for name in known if name.endswith(".py") and name != "handin.py"]
    tests = [name for name in code if name.startswith("tests/")]
    migrations = [name for name in code if name.startswith("migrations/")]
    parts = {"tests": tests, "migrations": migrations, "app": [n for n in code if n not in tests + migrations]}
    for part, names in parts.items():
        if names:
            texts[f"code-{part}.txt"] = join(names)
        else:
            missing.append(f"Python files for code-{part}.txt")
    for name in EVIDENCE:
        path = Path("evidence", f"{name}.txt")
        if path.is_file():
            texts[f"evidence/{name}.txt"] = path.read_text(encoding="utf-8")
        else:
            missing.append(str(path))

    for name, text in texts.items():
        (OUT / name).write_text(text, encoding="utf-8")
    size = sum(len(text) for text in texts.values())
    print(f"{len(texts)} files with {size} characters are in {OUT}/")
    if size > 300_000 or any(len(text.encode()) > 200_000 for text in texts.values()):
        print("That is too much for the page: 300,000 characters in all, and 200,000 bytes for one file.")
    if ".env" in known:
        print("STOP: Git knows your .env. Take it out with: git rm --cached .env. Then change every secret in it.")
    if missing:
        print("Missing:", *missing, sep="\n  ")


if __name__ == "__main__":
    main()
