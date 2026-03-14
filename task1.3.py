import argparse
import subprocess
if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--create-release",action="store_true")
    args=parser.parse_args()

    result = subprocess.run(["git", "tag"], capture_output=True, text=True)
    tags = result.stdout.strip().split("\n")
    print(tags)