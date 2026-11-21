import sys
from pathlib import Path


def main() -> None:
    print(f"Python version : {sys.version.split()[0]}")
    print(f"Python location: {sys.executable}")

    in_venv = sys.prefix != sys.base_prefix
    print(f"Inside virtual environment: {in_venv}")

    project_root = Path(__file__).resolve().parent.parent
    print(f"Project root   : {project_root}")

    expected_folders = ["data/raw", "data/clean", "src", "tests", "docs"]
    for folder in expected_folders:
        exists = (project_root / folder).is_dir()
        status = "OK" if exists else "MISSING"
        print(f"  {folder:<12} {status}")


if __name__ == "__main__":
    main()