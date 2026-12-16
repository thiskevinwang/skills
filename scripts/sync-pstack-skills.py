from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PORTS = ROOT / "skills/pstack"
README = ROOT / "README.md"
SOURCE = "https://github.com/cursor/plugins"
PATH = "pstack/skills"


def git(repo, *args, data=None):
    return subprocess.run(
        ["git", *args], cwd=repo, input=data, stdout=subprocess.PIPE, check=True
    ).stdout


def sync(repo):
    readme = README.read_text()
    pin = re.search(re.escape(SOURCE) + r"/tree/([0-9a-f]{40})/pstack\)", readme)
    if not pin:
        raise SystemExit("Missing upstream revision in README.md")
    old = pin[1]
    git(ROOT, "clone", "-q", "--single-branch", "-b", "main", SOURCE, str(repo))
    new = git(repo, "rev-parse", "HEAD").decode().strip()
    source = repo / PATH
    names = {p.parent.name for p in source.glob("*/SKILL.md")}
    previous = set(git(repo, "ls-tree", "--name-only", old + ":" + PATH).decode().splitlines())
    if not names or previous - names:
        raise SystemExit("Upstream removed or renamed skills. Review before syncing: " + str(previous - names))

    local = {p.parent.name for p in PORTS.glob("*/SKILL.md")}
    if previous - local or (names - previous) & local:
        raise SystemExit("Review missing ports or new names that overlap existing local skills.")
    if old == new:
        print(f"pstack is up to date at {old[:7]}")
        return
    if any(
        p.is_symlink() for tree in (source, PORTS)
        for p in tree.rglob("*") if "node_modules" not in p.parts
    ):
        raise SystemExit("Review symlinks before syncing pstack.")
    patch = git(repo, "diff", "--binary", old, new, "--", PATH)
    if not (repo / "pstack/LICENSE").read_text().startswith("MIT License"):
        raise SystemExit("Review the changed upstream license.")
    shutil.rmtree(source)
    shutil.copytree(PORTS, source, ignore=shutil.ignore_patterns("node_modules"))
    git(repo, "add", "-f", "-A", "--", PATH)
    baseline = git(repo, "write-tree").decode().strip()
    if patch:
        git(repo, "apply", "--3way", "--index", "-", data=patch)

    for name in sorted(names):
        skill = source / name
        doc = skill / "SKILL.md"
        text = doc.read_text()
        if name not in previous:
            if not re.search("^license:", text, re.M):
                text = text.replace("\n---\n", "\nlicense: MIT\n---\n", 1)
            if "disable-model-invocation: true" in text:
                text = re.sub(
                    r"""^(description: (?:["']|[>|]-?\n  )?)""",
                    r"\1Use only when explicitly requested. ", text, count=1, flags=re.M,
                )
            doc.write_text(text)
            section = "#### Principles" if name.startswith("principle-") else "### pstack"
            start = readme.index("- [", readme.index(section))
            end = readme.index("\n\n", start)
            link = f"- [{name}](skills/pstack/{name}/SKILL.md)"
            links = sorted([*readme[start:end].splitlines(), link])
            readme = readme[:start] + "\n".join(links) + readme[end:]
        shutil.copyfile(repo / "pstack/LICENSE", skill / "LICENSE")

    git(repo, "add", "-f", "-A", "--", PATH)
    delta = git(repo, "diff", "--cached", "--binary", "--relative=" + PATH, baseline, "--", PATH)
    vendor = rb"^\+.*(?:\bCursor\b|\.cursor/|\bGrok\b|\bCodex\b|subagent_type|AskQuestion|run_in_background|composer-\d|gpt-\d|claude-\w|gemini-\w|grok-\d)"
    if match := re.search(vendor, delta, re.M):
        print(match[0].decode(errors="replace"))
        raise SystemExit("New agent-specific instructions detected. Review upstream before syncing.")
    if delta:
        git(ROOT, "apply", "--directory=skills/pstack", "-", data=delta)
    readme = readme.replace(old, new).replace("plugins at " + old[:7], "plugins at " + new[:7])
    README.write_text(readme)
    print(f"pstack {old[:7]} -> {new[:7]} ({len(names)} upstream skills)")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        try:
            sync(Path(tmp) / "plugins")
        except subprocess.CalledProcessError as error:
            raise SystemExit("Git could not sync pstack. Review the errors above.") from error
