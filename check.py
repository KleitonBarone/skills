"""Check shared instructions without loading private notes or contacting services."""
import argparse
import os
from pathlib import Path
import re
from shutil import which
import sys

ROOT = Path(__file__).resolve().parent
SKILLS = ROOT / "skills"
FIXED = re.compile(
    r"(?i)\b(?:(?:origin/|latest |changes to [`\x27]?)(?:main|master)\b|gpt-\d[\w.-]*|claude-(?:opus|sonnet|haiku)-\d[\w.-]*)"
    r"|[a-z]:[\\/]users[\\/]|/home/[^/\s]+/|\bwsl(?:\.exe)?\s+-d\s+[a-z0-9]"
)


def inspect_doc(path):
    text = path.read_text(encoding="utf-8")
    label = path.relative_to(ROOT)
    for number, line in enumerate(text.splitlines(), 1):
        if FIXED.search(line):
            yield f"{label}:{number} check fixed runtime value"
        for target in re.findall(r"\]\(([^\s)#]+)(?:#[^)]*)?\)", line):
            if not re.match(r"\w+:", target) and not (path.parent / target).exists():
                yield f"{label}:{number} missing {target}"
    for resource in set(re.findall(r"\$skillRoot\\(scripts\\[\w.-]+)", text)):
        if not (path.parent / resource.replace("\\", "/")).is_file():
            yield f"{label} missing {resource}"
    if path.name == "SKILL.md":
        header, end, _ = text.partition("\n---\n")
        if not end or not header.startswith("---\n") or f"name: {path.parent.name}" not in header.splitlines():
            yield f"{label} needs matching skill metadata"
        if not re.search(r"(?m)^description: \S", header):
            yield f"{label} missing description"


def local_checks():
    tools = ["git", "node", "pnpm", "python python3", "yt-dlp", "ffmpeg", "ffprobe", "rg"]
    if os.name == "nt":
        tools.extend(["wsl.exe", "pwsh", "codex", "claude"])
    for options in tools:
        if not any(which(command) for command in options.split()):
            yield f"Missing tool on PATH: {options}"
    home = Path.home()
    codex = Path(os.getenv("CODEX_HOME", home / ".codex"))
    claude = Path(os.getenv("CLAUDE_CONFIG_DIR", home / ".claude"))
    source = ROOT / "AGENTS.md"
    if (codex / "AGENTS.md").resolve() != source:
        yield "Codex instructions do not resolve to this checkout"
    config = claude / "CLAUDE.md"
    if not config.exists():
        yield f"Missing {config}"
    elif config.resolve() != source:
        imports = re.findall(r"(?m)^@(.+)$", config.read_text(encoding="utf-8"))
        if not any((claude / Path(item.strip()).expanduser()).resolve() == source for item in imports):
            yield "Claude does not import this checkout's instructions"
    if (claude / "skills").resolve() != SKILLS.resolve():
        yield "Claude skills do not resolve to this checkout"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--local", action="store_true", help="also check workstation tools and paths")
    args = parser.parse_args()
    folders = sorted(
        p for p in SKILLS.iterdir()
        if p.is_dir() and not p.name.startswith(".") and p.name != "synced"
    )
    docs = [ROOT / "AGENTS.md", ROOT / "README.md"]
    problems = []
    for folder in folders:
        docs.append(folder / "SKILL.md")
        docs.extend((folder / "references").glob("*.md"))
    for path in docs:
        if not path.is_file():
            problems.append(f"Missing {path.relative_to(ROOT)}")
        else:
            problems.extend(inspect_doc(path))
    global_rules = docs[0].read_text(encoding="utf-8") if docs[0].is_file() else ""
    for name in re.findall(r"`([\w-]+)` skill", global_rules):
        if not (SKILLS / name / "SKILL.md").is_file():
            problems.append(f"Missing global skill {name}")
    if args.local:
        problems.extend(local_checks())
    if problems:
        sys.exit("\n".join(problems))
    print(f"Checked {len(folders)} skills and {len(docs)} documents.")


if __name__ == "__main__":
    main()
