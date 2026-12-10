
import hashlib
import os

def hash_file(path):
    sha256 = hashlib.sha256()

    try:
        with open(path, "rb") as file:
            while True:
                chunk = file.read(4096)

                if not chunk:
                    break

                sha256.update(chunk)

        return sha256.hexdigest()

    except (FileNotFoundError, PermissionError, OSError) as error:
        print(f"[ERROR] {path}: {error}")
        return None


def scan_folder(folder):
    if not os.path.isdir(folder):
        print("[ERROR] Folder does not exist!")
        return

    print("\n===== FILEWATCH: SHA-256 SCANNER =====\n")

    for filename in sorted(os.listdir(folder)):
        path = os.path.join(folder, filename)

        if os.path.isfile(path):
            file_hash = hash_file(path)

            if file_hash:
                print(f"File: {filename}")
                print(f"SHA-256: {file_hash}")
                print("-" * 60)


if __name__ == "__main__":
    scan_folder("test_folder")
