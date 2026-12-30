"""Copy superseded license texts from Git history into the Kimishimi archive."""
from datetime import datetime, timezone
from pathlib import Path
import subprocess

EDITIONS = {
    "Kimishimi-Standart.md": "Standart",
    "Kimishimi-For-GIT.md": "For GIT",
    "LICENSE.md": "Permissions",
}
SOURCE = "https://github.com/grabchevsky/The-Kimishimi-Project-/commit/"
ARCHIVE = Path("archive")
INDEX = ARCHIVE / "README.md"
HEADER = "| --- | --- | ---: | --- |\n"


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
    known = {oid for _, oid in files("HEAD", *EDITIONS, "archive/")}
    commits = git("rev-list", "--reverse", "--topo-order", "--full-history",
                  "--timestamp", "HEAD", "--", *EDITIONS).decode().splitlines()
    for record in commits:
        seconds, commit = record.split()
        date = datetime.fromtimestamp(int(seconds), timezone.utc)
        for name, oid in files(commit, *EDITIONS):
            if name not in EDITIONS or oid in known:
                continue
            known.add(oid)
            folder = Path(name).stem
            path = ARCHIVE / folder / f"{date:%Y-%m-%d}-{commit[:12]}.md"
            yield path, oid, date, commit, EDITIONS[name]


def main():
    if git("rev-parse", "--is-shallow-repository").strip() != b"false":
        raise SystemExit("Fetch full history before archiving.")
    if INDEX.resolve() != INDEX.absolute():
        raise SystemExit("The archive must be a regular directory and index.")
    index = INDEX.read_text(encoding="utf-8")
    if index.count(HEADER) != 1:
        raise SystemExit("Missing or ambiguous archive table.")
    rows = []
    for path, oid, date, commit, title in collect():
        if path.resolve() != path.absolute():
            raise SystemExit(f"Unexpected link in {path}")
        path.parent.mkdir(exist_ok=True)
        with path.open("xb") as dest:
            subprocess.run(["git", "cat-file", "blob", oid], stdout=dest, check=True)
        if git("hash-object", "--no-filters", str(path)).decode().strip() != oid:
            raise SystemExit(f"Copy mismatch in {path}")
        relative = path.relative_to(ARCHIVE).as_posix()
        rows.append(f"| {date:%Y-%m-%d %H:%M:%S} | [{title}](./{relative}) | "
                    f"{path.stat().st_size:,} | [TKP `{commit[:8]}`]({SOURCE}{commit}) |\n")
        print(f"Archived {path}")
    if rows:
        INDEX.write_text(index.replace(HEADER, HEADER + "".join(reversed(rows))),
                         encoding="utf-8")


if __name__ == "__main__":
    main()
