"""Build or check the downloadable skill from the plugin's Markdown sources."""

import argparse
import io
from pathlib import Path
import re
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "plugins/attunemail/skills/attunemail-email-editor"
DOWNLOAD = ROOT / "downloads" / (SKILL.name + ".zip")


def sources():
    entry = SKILL / "SKILL.md"
    files = [entry, *sorted((SKILL / "references").glob("*.md"))]
    if any(f.is_symlink() or not f.is_file() or f.resolve().parent not in
           (SKILL, SKILL / "references") for f in files):
        raise SystemExit("Expected regular files inside the skill directory.")

    # Each topic must match its public guide and have exactly one offline copy.
    text = entry.read_text(encoding="utf-8")
    topics = []
    for line in text.splitlines():
        if "](references/" not in line:
            continue
        live = re.search(r"\]\(https://www\.attunemail\.com/docs/([a-z0-9-]+)\)", line)
        local = re.findall(r"\]\(references/([a-z0-9-]+)\.md\)", line)
        if not live or local != [live[1]]:
            raise SystemExit("Check the live and bundled topic links in SKILL.md.")
        topics.extend(local)
    if not topics or sorted(topics) != [f.stem for f in files[1:]]:
        raise SystemExit("The topic list and offline guides disagree.")
    return {f.relative_to(SKILL.parent).as_posix(): f.read_bytes() for f in files}


def package(contents):
    output = io.BytesIO()
    with ZipFile(output, "w") as archive:
        for name, data in contents.items():
            info = ZipInfo(name)  # Fixed timestamp, permissions and order.
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
    return output.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail on a stale ZIP without writing files.")
    args = parser.parse_args()
    contents = sources()
    if args.check:
        # Compression can differ across platforms. Check extracted bytes and paths.
        with ZipFile(DOWNLOAD) as archive:
            if archive.namelist() != list(contents) or any(
                archive.read(name) != data for name, data in contents.items()
            ):
                raise SystemExit("Stale ZIP. Run python3 scripts/package_skill.py to rebuild.")
    else:
        DOWNLOAD.parent.mkdir(exist_ok=True)
        DOWNLOAD.write_bytes(package(contents))
    print(f"{DOWNLOAD.name} matches SKILL.md and {len(contents) - 1} guides.")


if __name__ == "__main__":
    main()
