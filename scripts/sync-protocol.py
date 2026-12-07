"""Copy the canonical research protocol, schema, and verifier to each skill."""

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FILES = {
    "_shared/evidence-protocol.md": "references/evidence-protocol.md",
    "_shared/audit.schema.json": "references/audit.schema.json",
    "scripts/verify-audit.py": "scripts/verify-audit.py",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if any bundled copy differs.")
    args = parser.parse_args()
    stale = []
    for source, relative in FILES.items():
        payload = (ROOT / source).read_bytes()
        for manifest in sorted((ROOT / "skills").glob("*/SKILL.md")):
            destination = manifest.parent / relative
            if destination.is_file() and destination.read_bytes() == payload:
                continue
            if args.check:
                stale.append(destination.relative_to(ROOT).as_posix())
            else:
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(payload)
    if stale:
        parser.exit(1, "Run python scripts/sync-protocol.py to refresh:\n" + "\n".join(stale) + "\n")


if __name__ == "__main__":
    main()
