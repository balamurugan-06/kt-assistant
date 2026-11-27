import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"

TEAM = [
    {"username": "arjun.m",  "full_name": "Arjun Mehta",   "role": "Tech Lead",         "joined": "2023-01-09", "status": "active",  "last_day": None},
    {"username": "ravi.k",   "full_name": "Ravi Kumar",    "role": "Developer",         "joined": "2023-03-01", "status": "leaving", "last_day": "2026-12-31"},
    {"username": "priya.n",  "full_name": "Priya Nair",    "role": "Developer",         "joined": "2024-02-12", "status": "active",  "last_day": None},
    {"username": "anita.s",  "full_name": "Anita Sharma",  "role": "Developer",         "joined": "2023-05-15", "status": "left",    "last_day": "2026-06-30"},
    {"username": "kiran.p",  "full_name": "Kiran Patel",   "role": "Developer",         "joined": "2025-07-01", "status": "active",  "last_day": None},
    {"username": "sneha.r",  "full_name": "Sneha Reddy",   "role": "QA Engineer",       "joined": "2023-08-21", "status": "active",  "last_day": None},
    {"username": "vikram.j", "full_name": "Vikram Joshi",  "role": "QA Engineer",       "joined": "2024-10-07", "status": "active",  "last_day": None},
    {"username": "deepak.t", "full_name": "Deepak Thomas", "role": "DevOps Engineer",   "joined": "2023-02-01", "status": "active",  "last_day": None},
    {"username": "meera.v",  "full_name": "Meera Varma",   "role": "Support Engineer",  "joined": "2024-04-15", "status": "active",  "last_day": None},
    {"username": "mohan.r",  "full_name": "Mohan Rao",     "role": "Support Engineer",  "joined": "2023-06-05", "status": "left",    "last_day": "2026-08-15"},
]


def write_team(output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    file_path = output_dir / "team.json"
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(TEAM, f, indent=2)
    return file_path


def main() -> None:
    team_file = write_team(RAW_DIR)
    print(f"Wrote {len(TEAM)} team members to {team_file}")


if __name__ == "__main__":
    main()