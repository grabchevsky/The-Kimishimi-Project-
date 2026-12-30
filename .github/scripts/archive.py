"""Copy superseded license texts from Git history into the Kimishimi archive."""
from datetime import datetime, timezone
from pathlib import Path
import subprocess

EDITIONS = {
    "Kimishimi-Standart.md": "Standart",
    "Kimishimi-For-GIT.md": "For GIT",
    "LICENSE.md": "Permissions",
}
HISTORY = {
    **EDITIONS,
    "Kimishimi-For-Services.md": "For Services",
}
SOURCE = "https://github.com/grabchevsky/The-Kimishimi-Project-/commit/"
ARCHIVE = Path("archive")
INDEX = ARCHIVE / "README.md"
HEADER = ("| Version | Published (UTC) | Text | Bytes | Source |\n"
          "| --- | --- | --- | ---: | --- |\n")


def git(*args):
    return subprocess.check_output(["git", *args])


def files(commit, *paths):
    for item in git("ls-tree", "-rz", commit, "--", *paths).split(b"\0"):
        if item:
            meta, path = item.split(b"\t", 1)
            mode, kind, oid = meta.decode().split()
            if kind == "blob" and mode in ("100644", "100755"):
                yield path.decode(), oid


def collect():
    # Revisit the full history so a single push can replace several versions.
    known = {oid for _, oid in files("HEAD", *HISTORY, "archive/")}
    commits = git("rev-list", "--reverse", "--topo-order", "--full-history",
                  "--timestamp", "HEAD", "--", *HISTORY).decode().splitlines()
    for record in commits:
        seconds, commit = record.split()
        date = datetime.fromtimestamp(int(seconds), timezone.utc)
        for name, oid in files(commit, *HISTORY):
            if name not in HISTORY or oid in known:
                continue
            known.add(oid)
            folder = Path(name).stem
            path = ARCHIVE / folder / f"{date:%Y-%m-%d}-{commit[:12]}.md"
            yield path, oid, date, commit, HISTORY[name]


def version(row):
    return int(row.split(" | ", 1)[0].removeprefix("| v"))


def edition_indexes(rows):
    for name, title in HISTORY.items():
        folder = Path(name).stem
        path = ARCHIVE / folder / "README.md"
        if path.resolve() != path.absolute():
            raise SystemExit(f"Unexpected link in {path}")
        prefix = f"](./{folder}/"
        links = [row.replace(prefix, "](./") for row in rows if prefix in row]
        if not links:
            continue
        current = f"[Current text](../../{name}) · " if name in EDITIONS else "Archive only · "
        text = (f"# Kimishimi · {title}\n\n"
                f"{current}[All versions](../README.md)\n\n"
                + HEADER + "\n".join(links) + "\n")
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            path.write_text(text, encoding="utf-8")


def main():
    if git("rev-parse", "--is-shallow-repository").strip() != b"false":
        raise SystemExit("Fetch full history before archiving.")
    if INDEX.resolve() != INDEX.absolute():
        raise SystemExit("The archive must be a regular directory and index.")
    index = INDEX.read_text(encoding="utf-8")
    if index.count(HEADER) != 1:
        raise SystemExit("Missing or ambiguous archive table.")
    intro, table = index.split(HEADER)
    body, separator, notes = table.partition("\n\n")
    rows = body.splitlines()
    # One edition can be superseded before the others from the same release.
    versions = {row.split(SOURCE, 1)[1].split(")", 1)[0]: version(row)
                for row in rows if SOURCE in row}
    latest = max(map(version, rows), default=0)
    for path, oid, date, commit, title in collect():
        if path.resolve() != path.absolute():
            raise SystemExit(f"Unexpected link in {path}")
        path.parent.mkdir(exist_ok=True)
        with path.open("xb") as dest:
            subprocess.run(["git", "cat-file", "blob", oid], stdout=dest, check=True)
        if git("hash-object", "--no-filters", str(path)).decode().strip() != oid:
            raise SystemExit(f"Copy mismatch in {path}")
        relative = path.relative_to(ARCHIVE).as_posix()
        if commit not in versions:
            latest += 1
            versions[commit] = latest
        label = f"v{versions[commit]}"
        rows.append(f"| {label} | {date:%Y-%m-%d %H:%M:%S} | [{title}](./{relative}) | "
                    f"{path.stat().st_size:,} | [TKP `{commit[:8]}`]({SOURCE}{commit}) |")
        print(f"Archived {path} as {label}")
    rows.sort(key=version, reverse=True)
    updated = intro + HEADER + "\n".join(rows) + separator + notes
    if updated != index:
        INDEX.write_text(updated, encoding="utf-8")
    edition_indexes(rows)


if __name__ == "__main__":
    main()
