import hashlib
import sys


def calculate_hashes(filename):
    md5_hash = hashlib.md5()
    sha1_hash = hashlib.sha1()
    sha256_hash = hashlib.sha256()

    with open(filename, "rb") as file:
        while True:
            chunk = file.read(4096)

            if not chunk:
                break

            md5_hash.update(chunk)
            sha1_hash.update(chunk)
            sha256_hash.update(chunk)

    return {
        "md5": md5_hash.hexdigest(),
        "sha1": sha1_hash.hexdigest(),
        "sha256": sha256_hash.hexdigest(),
    }


def main():
    if len(sys.argv) < 2:
        print("Usage: python hash_checker.py <file_name> [expected_sha256]")
        return

    filename = sys.argv[1]
    expected_sha256 = sys.argv[2].lower() if len(sys.argv) >= 3 else None

    try:
        hashes = calculate_hashes(filename)
    except FileNotFoundError:
        print("Error: file not found.")
        return

    print("\n===== HASH INTEGRITY REPORT =====")
    print(f"File: {filename}\n")
    print(f"MD5:    {hashes['md5']}")
    print(f"SHA1:   {hashes['sha1']}")
    print(f"SHA256: {hashes['sha256']}")

    if expected_sha256:
        print()

        if hashes["sha256"] == expected_sha256:
            print("Integrity check: PASSED")
        else:
            print("Integrity check: FAILED")
            print(f"Expected SHA256: {expected_sha256}")


if __name__ == "__main__":
    main()

