"""Check both editions, or copy shared permissions into both with --write."""
import argparse
from pathlib import Path

EDITIONS = {"Kimishimi-Standart.md": 128_000, "Kimishimi-For-GIT.md": 14_210}
MARKER = b"## Kimishimi in action\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    common = Path("LICENSE.md").read_bytes().partition(b"\n")[2]
    if not common.startswith(b"===\n") or not common.endswith(b"\n") or MARKER in common:
        raise SystemExit("Check the title, permissions and final newline in LICENSE.md.")
    updates = {}
    for name, count in EDITIONS.items():
        path = Path(name)
        original = path.read_bytes()
        head, marker, examples = original.partition(MARKER)
        title = head.partition(b"\n")[0]
        if not title or not marker or not examples or MARKER in examples:
            raise SystemExit(f"Check the title and examples in {name}.")
        result = title + b"\n" + common + marker + examples
        lines = result.splitlines()
        if len(lines) != count or len(set(lines)) != count:
            raise SystemExit(f"{name} needs {count:,} distinct lines.")
        if name == "Kimishimi-For-GIT.md" and len(result) >= 999_990:
            raise SystemExit("For GIT must stay below 999,990 bytes.")
        if result != original:
            updates[path] = result
        print(f"{name} · {count:,} lines · {len(result):,} bytes")
    if updates and not args.write:
        raise SystemExit("Permissions differ. Run python3 .github/scripts/editions.py --write")
    # Validate both candidates before writing either. Titles and examples stay local.
    for path, result in updates.items():
        path.write_bytes(result)


if __name__ == "__main__":
    main()
