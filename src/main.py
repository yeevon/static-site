import os
import sys

from pathlib import Path

from deploy import deploy
from html_generator import generate_pages_recursive


def main():
    base = '/'
    if len(sys.argv) > 1:
        base = sys.argv[1]
    cwd = os.getcwd()
    deploy(Path(cwd + "/static"), Path(cwd + "/docs"))
    generate_pages_recursive(
        Path(cwd + "/content"),
        Path(cwd + "/"),
        Path(cwd + "/docs"),
        base
    )

if __name__ == "__main__":
    main()

