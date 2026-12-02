"""Verify the current installable package for one Skill or the whole catalog."""
import argparse
import json
import re
from pathlib import Path

from manage_install import candidate_package_digest, git_tree_hash, sha256


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_packages(root, selected=None, *, catalog=None):
    failures = []
    if catalog is None:
        catalog = read_json(root / "release" / "skills.json")
    if not isinstance(catalog, dict) or not catalog:
        raise ValueError("Skill catalog must contain at least one product")
    slugs = [selected] if selected else sorted(catalog)
    for slug in slugs:
        if slug not in catalog or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
            failures.append(f"Unknown Skill: {slug}")
            continue
        path = f"skills/{slug}"
        try:
            spec = catalog[slug]["source"]
            relative = spec["candidate"]
            if (spec["package_path"] != path or not re.fullmatch(
                    rf"release/{re.escape(slug)}/v[0-9]+[.][0-9]+[.][0-9]+-candidate[.]json", relative)):
                raise ValueError("source package and candidate descriptor must belong to this Skill")
            descriptor = read_json(root / relative)
            package = descriptor["package"]
            if descriptor["product"] != slug or package["path"] != path:
                raise ValueError("descriptor package identity mismatch")
            folder = root / path
            tree = git_tree_hash(folder)
            files = {p.relative_to(folder).as_posix(): sha256(p)
                     for p in folder.rglob("*") if p.is_file()}
            declared = package["files"]
            if (set(declared) != set(files) or len(files) != package["file_count"]
                    or (isinstance(declared, dict) and declared != files)):
                raise ValueError("package file inventory or digest mismatch")
            if tree != package["tree"] or candidate_package_digest(files) != package["sha256"]:
                raise ValueError("package tree or package digest mismatch")
        except (OSError, ValueError, KeyError, TypeError, RuntimeError) as error:
            failures.append(f"{slug}: {error}")
    return failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skill")
    args = parser.parse_args()
    try:
        failures = check_packages(Path(__file__).resolve().parents[1], args.skill)
    except (OSError, ValueError, TypeError) as error:
        failures = [f"Skill catalog unreadable: {error}"]
    print(json.dumps({"result": "FAIL" if failures else "PASS", "failures": failures}))
    return bool(failures)


if __name__ == "__main__":
    raise SystemExit(main())
