
import os
import json
import hashlib
import argparse


def hash_file(filepath):
    sha256 = hashlib.sha256()

    with open(filepath, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def build_snapshot(folder):
    snapshot = {}

    for root, dirs, files in os.walk(folder):
        for filename in files:
            filepath = os.path.join(root, filename)
            relative_path = os.path.relpath(filepath, folder)

            snapshot[relative_path] = hash_file(filepath)

    return snapshot


def save_baseline(snapshot, baseline_file="baseline.json"):
    with open(baseline_file, "w") as file:
        json.dump(snapshot, file, indent=4)

    print("[+] Baseline saved successfully!")


def load_baseline(baseline_file="baseline.json"):
    with open(baseline_file, "r") as file:
        return json.load(file)


def check_changes(folder, baseline_file="baseline.json"):
    old_snapshot = load_baseline(baseline_file)
    new_snapshot = build_snapshot(folder)

    old_files = set(old_snapshot.keys())
    new_files = set(new_snapshot.keys())

    added = new_files - old_files
    deleted = old_files - new_files

    common = old_files & new_files

    modified = {
        path for path in common
        if old_snapshot[path] != new_snapshot[path]
    }

    print("\n========== FILEWATCH REPORT ==========")

    print("\n[ADDED]")
    for path in sorted(added):
        print(" ", path)

    print("\n[MODIFIED]")
    for path in sorted(modified):
        print(" ", path)

    print("\n[DELETED]")
    for path in sorted(deleted):
        print(" ", path)

    if not added and not modified and not deleted:
        print("\n[OK] No changes detected!")

    print("\n======================================")


def main():
    parser = argparse.ArgumentParser(
        description="File Integrity Monitoring Tool"
    )

    subparsers = parser.add_subparsers(
        dest="command", required=True
    )

    baseline_parser = subparsers.add_parser("baseline")
    baseline_parser.add_argument("folder")

    check_parser = subparsers.add_parser("check")
    check_parser.add_argument("folder")

    args = parser.parse_args()

    if args.command == "baseline":
        snapshot = build_snapshot(args.folder)
        save_baseline(snapshot)

    elif args.command == "check":
        check_changes(args.folder)


if __name__ == "__main__":
    main()
