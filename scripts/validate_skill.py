from pathlib import Path
import re
import sys


SKILL_NAME = "agent-project-workflow"


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    skill = root / "skill" / SKILL_NAME
    entry = skill / "SKILL.md"
    metadata = skill / "agents" / "openai.yaml"

    errors: list[str] = []
    if not entry.is_file():
        errors.append(f"missing {entry}")
    if not metadata.is_file():
        errors.append(f"missing {metadata}")

    if entry.is_file():
        text = entry.read_text(encoding="utf-8")
        parts = text.split("---", 2)
        if len(parts) < 3 or parts[0].strip():
            errors.append("SKILL.md must start with YAML frontmatter")
            frontmatter = ""
        else:
            frontmatter = parts[1]

        for key in ("name:", "description:"):
            if key not in frontmatter:
                errors.append(f"SKILL.md frontmatter missing {key}")
        if f"name: {SKILL_NAME}" not in frontmatter:
            errors.append(f"SKILL.md name must be {SKILL_NAME}")

        for reference in re.findall(r"\]\((references/[^)]+)\)", text):
            if not (skill / reference).is_file():
                errors.append(f"missing referenced file {reference}")

    if metadata.is_file():
        metadata_text = metadata.read_text(encoding="utf-8")
        if 'display_name:' not in metadata_text:
            errors.append("openai.yaml is missing interface.display_name")
        if 'short_description:' not in metadata_text:
            errors.append("openai.yaml is missing interface.short_description")
        if "$agent-project-workflow" not in metadata_text:
            errors.append("openai.yaml default_prompt must mention $agent-project-workflow")

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    print("Skill repository structure is valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
