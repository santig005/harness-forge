"""Check that the marketplace is installable and that its documentation points at things that exist.

usage: python scripts/check.py    (standard library only; exits 1 and lists every problem)

Complements `claude plugin validate`, which needs the CLI and does not follow the paths and slash
commands that skills and READMEs mention.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
problems = []


def problem(path, message):
    problems.append(f"{path.relative_to(ROOT).as_posix()}: {message}")


def load(path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        return problem(path, f"cannot be read as JSON ({error})")
    return data if isinstance(data, dict) else problem(path, "is not a JSON object")


def check_manifests():
    """Return {plugin name: folder} for the plugins the marketplace lists."""
    path = ROOT / ".claude-plugin" / "marketplace.json"
    market = load(path) or {}
    if not market.get("name") or not (market.get("owner") or {}).get("name"):
        problem(path, "needs `name` and `owner.name`")
    plugins, manifests = {}, {}
    for entry in market.get("plugins", []):
        name, source = entry.get("name"), entry.get("source")
        if not name or not isinstance(source, str) or not source.startswith("./"):
            problem(path, f"plugin {name!r} needs a name and a source starting with ./")
            continue
        manifest_path = ROOT / source / ".claude-plugin" / "plugin.json"
        manifest = load(manifest_path) or {}
        plugins[name], manifests[name] = (ROOT / source).resolve(), (manifest_path, manifest)
        if manifest and manifest.get("name") != name:
            problem(manifest_path, f"is named {manifest.get('name')!r} but the marketplace lists {name!r}")
        if manifest and not re.fullmatch(r"\d+\.\d+\.\d+", str(manifest.get("version"))):
            problem(manifest_path, "needs a `version` such as 1.2.3 (AGENTS.md, rule 6)")
    for manifest_path, manifest in manifests.values():
        for dependency in manifest.get("dependencies", []):
            if isinstance(dependency, str) and dependency not in plugins:
                problem(manifest_path, f"depends on {dependency!r}, which the marketplace does not list")
    listed = {manifest_path.resolve() for manifest_path, _ in manifests.values()}
    for manifest_path in ROOT.glob("**/.claude-plugin/plugin.json"):
        if manifest_path.resolve() not in listed:
            problem(manifest_path, "is not listed in marketplace.json")
    return plugins


def check_frontmatter(path, expected_name):
    """Frontmatter here is flat `key: value` lines, so this covers it without a YAML dependency."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        return problem(path, "needs frontmatter between --- lines, starting on line 1")
    fields = {}
    for line in lines[1 : lines.index("---", 1)]:
        match = re.fullmatch(r"([a-z-]+):\s+(.+)", line)
        if not match:
            problem(path, f"frontmatter line is not `key: value`: {line!r}")
            continue
        key, value = match.groups()
        fields[key] = value
        # Unquoted, these stop the YAML from parsing (or cut the value), and Claude Code then loads
        # the skill without a description.
        if value[0] not in "\"'" and (": " in value or " #" in value or value.endswith(":") or value[0] in "{&*!|>%@`"):
            problem(path, f"`{key}` must be quoted to be valid YAML")
    if fields.get("name") != expected_name:
        problem(path, f"`name` is {fields.get('name')!r}, expected {expected_name!r}")
    if not fields.get("description"):
        problem(path, "needs a `description`")


def check_references(path, plugins):
    text = path.read_text(encoding="utf-8")
    for target in re.findall(r"\]\(([^)\s]+)\)", text):
        target = target.split("#")[0]
        if target and not re.match(r"[a-z]+:", target) and not (path.parent / target).exists():
            problem(path, f"link to missing file {target}")
    for plugin, skill in re.findall(r"(?<![\w/])/([a-z-]+):([a-z-]+)", text):
        if plugin in plugins and not (plugins[plugin] / "skills" / skill / "SKILL.md").is_file():
            problem(path, f"mentions /{plugin}:{skill}, which does not exist")
    home = next((folder for folder in plugins.values() if folder in path.parents), None)
    if not home:
        return
    # Each plugin is installed on its own, so a skill's ../ path must not leave the plugin folder.
    for target in re.findall(r"(?:\.\./)+[\w./-]*", text):
        resolved = (path.parent / target).resolve()
        if not resolved.exists() or not resolved.is_relative_to(home):
            problem(path, f"{target} does not exist inside the plugin")
    for target in re.findall(r"(?:<pack>/|`)(tools/[\w./-]+)", text):
        if not (home / target).exists():
            problem(path, f"{target} does not exist in the plugin")


def main():
    plugins = check_manifests()
    skills = [path for folder in plugins.values() for path in sorted(folder.glob("skills/*/SKILL.md"))]
    agents = [path for folder in plugins.values() for path in sorted(folder.glob("agents/*.md"))]
    for path in skills:
        check_frontmatter(path, path.parent.name)
    for path in agents:
        check_frontmatter(path, path.stem)

    # Templates hold {{placeholders}}, and lesson files are records of the past: neither is checked.
    docs = [
        path
        for path in sorted(ROOT.glob("**/*.md"))
        if "templates" not in path.parts and path.parent.name not in ("inbox", "applied")
    ]
    for path in docs:
        check_references(path, plugins)

    for path in ROOT.glob("packs/*/templates/*.json"):
        load(path)
    scripts = sorted(ROOT.glob("**/*.py"))
    for path in scripts:
        try:
            compile(path.read_text(encoding="utf-8"), str(path), "exec")
        except SyntaxError as error:
            problem(path, f"does not compile: {error}")

    for line in problems:
        print(line)
    print(
        f"{len(problems)} problem(s) in {len(plugins)} plugins, {len(skills)} skills, {len(agents)} agents, "
        f"{len(docs)} documents and {len(scripts)} Python files"
    )
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
