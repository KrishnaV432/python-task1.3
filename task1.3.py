import subprocess
import argparse
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Create RC and Release tags locally")
    parser.add_argument("--create-release", action="store_true", help="Also create a release tag")
    args = parser.parse_args()

    result = subprocess.run(["git", "tag"], capture_output=True, text=True)
    if result.returncode != 0:
        print("Error: Not a git repository!")
        exit(1)

    tags = result.stdout.strip().split("\n")
    if tags == ['']:
        tags = []

    rc_tags = [tag for tag in tags if tag.startswith("rc/")]
    def rc_key(tag):
        x, y, z = map(int, tag.replace("rc/", "").split("."))
        return (x, y, z)

    rc_tags.sort(key=rc_key)
    latest_rc = rc_tags[-1] if rc_tags else "rc/1.0.0"


    x, y, z = map(int, latest_rc.replace("rc/", "").split("."))
    y += 1
    new_rc = f"rc/{x}.{y}.{z}"

    subprocess.run(["git", "tag", new_rc], check=True)
    print("Created RC tag:", new_rc)

    if args.create_release:
        release_tag = new_rc.replace("rc/", "")
        subprocess.run(["git", "tag", release_tag], check=True)
        print("Created release tag:", release_tag)

    result = subprocess.run(["git", "tag"], capture_output=True, text=True)
    all_tags = result.stdout.strip().split("\n")
    print("All tags now:", all_tags)