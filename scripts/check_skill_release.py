"""Check that a standalone Skill ZIP contains the reviewed release materials."""

import argparse
import json
from pathlib import Path, PurePosixPath
import re
import zipfile

from check_release_artifact import zip_members


CODE_BLOCK = re.compile(
    r"^ {0,3}(?P<fence>\x60{3,}|~{3,})[^\r\n]*\r?\n"
    r"(?P<body>.*?)^ {0,3}(?P=fence)[ \t]*(?=\r?$)",
    re.MULTILINE | re.DOTALL,
)


def relative_path(value):
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts or "\\" in value or ":" in value or not path.parts:
        raise argparse.ArgumentTypeError("Use a path relative to the Skill directory.")
    return path.as_posix()


def verify(args):
    source = args.source.resolve()
    version = args.version.removeprefix("v")
    version_pattern = re.compile(r"(?<![\w.])v?" + re.escape(version) + r"(?![\w.])")
    if not version or not args.install_source.strip():
        raise ValueError("Supply a concrete version and install source.")
    pages = tuple(dict.fromkeys(args.page))
    assets = tuple(dict.fromkeys(args.asset))
    if len(pages) < 2:
        raise ValueError("Select separate Chinese and English introduction documents.")

    frontmatter = (source / "SKILL.md").read_text(encoding="utf-8-sig").split("---", 2)
    if len(frontmatter) < 3:
        raise ValueError("SKILL.md needs YAML frontmatter.")
    skill_name = re.search(r"^name:\s*['\"]?([\w-]+)", frontmatter[1], re.MULTILINE)
    declared = re.search(r"^[ \t]+version:[ \t]*['\"]?([^'\"\s]+)", frontmatter[1], re.MULTILINE)
    if not skill_name:
        raise ValueError("SKILL.md needs a Skill name.")
    if declared and declared.group(1).removeprefix("v") != version:
        raise ValueError("SKILL.md version differs from the intended release.")

    with zipfile.ZipFile(args.archive) as archive:
        members = {}
        for item, parts in zip_members(archive):
            if item.is_dir():
                continue
            if len(parts) < 2 or parts[0] != skill_name.group(1):
                raise ValueError(f"Unexpected ZIP root in {item.filename}")
            members["/".join(parts[1:])] = item

        staged = {file.relative_to(source).as_posix() for file in source.rglob("*") if file.is_file()}
        required = staged | {"SKILL.md", *pages, *assets}
        missing = sorted(required - members.keys())
        if missing:
            raise ValueError("Missing release files in ZIP: " + ", ".join(missing))

        for relative, member in members.items():
            file = (source / relative).resolve()
            if not file.is_relative_to(source) or not file.is_file():
                raise ValueError(f"ZIP file has no corresponding candidate file: {relative}")
            if archive.read(member) != file.read_bytes():
                raise ValueError(f"ZIP file differs from candidate: {relative}")

        for page in pages:
            text = archive.read(members[page]).decode("utf-8-sig")
            blocks = [match.group("body") for match in CODE_BLOCK.finditer(text)]
            if not any(args.install_source in block and version_pattern.search(block) for block in blocks):
                raise ValueError(f"No fenced install block contains the expected source and version: {page}")

    return {
        "skill": skill_name.group(1),
        "version": version,
        "matched_zip_files": len(members),
        "install_documents": list(pages),
        "required_assets": list(assets),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--source", required=True, type=Path, help="The staged standalone Skill directory")
    parser.add_argument("--version", required=True, help="The version being released, such as 1.2.2")
    parser.add_argument("--install-source", required=True, help="Repository slug or other exact fixed install source")
    parser.add_argument("--page", required=True, action="append", type=relative_path, help="Introduction Markdown path. Repeat for each language.")
    parser.add_argument("--asset", required=True, action="append", type=relative_path, help="Required workflow, preview or example asset path. Repeat per file.")
    args = parser.parse_args()
    try:
        result = verify(args)
    except (OSError, ValueError, zipfile.BadZipFile) as exc:
        parser.exit(1, f"Skill release check failed: {exc}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
