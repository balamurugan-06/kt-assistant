import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"
STAGING_DIR = PROJECT_ROOT / "data" / "staging"


def make_document(doc_id: str, source_type: str, title: str, author: str | None,
                  date: str | None, text: str, source_path: Path) -> dict:
    return {
        "doc_id": doc_id,
        "source_type": source_type,
        "title": title,
        "author": author,
        "date": date,
        "text": text,
        "source_path": source_path.relative_to(PROJECT_ROOT).as_posix(),
        "ingested_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }


def ticket_to_text(ticket: dict) -> str:
    parts = [
        f"Title: {ticket['title']}",
        f"Description: {ticket['description']}",
        f"Resolution: {ticket['resolution'] or 'Not resolved yet'}",
    ]
    for comment in ticket["comments"]:
        parts.append(f"Comment by {comment['author']} on {comment['date']}: {comment['text']}")
    return "\n".join(parts)


def read_tickets(file_path: Path) -> list[dict]:
    with open(file_path, encoding="utf-8") as f:
        tickets = json.load(f)

    documents = []
    for ticket in tickets:
        documents.append(make_document(
            doc_id=f"ticket:{ticket['ticket_id']}",
            source_type="ticket",
            title=f"{ticket['ticket_id']} {ticket['title']}",
            author=ticket["assignee"],
            date=ticket["resolved"] or ticket["created"],
            text=ticket_to_text(ticket),
            source_path=file_path,
        ))
    return documents


def parse_front_matter(text: str) -> tuple[dict, str]:
    if not text.startswith("---"):
        return {}, text

    _, header, body = text.split("---", 2)
    meta = {}
    for line in header.strip().splitlines():
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip()
    return meta, body.strip()


def read_markdown_folder(folder: Path, source_type: str) -> list[dict]:
    documents = []
    for file_path in sorted(folder.glob("*.md")):
        meta, body = parse_front_matter(file_path.read_text(encoding="utf-8"))
        documents.append(make_document(
            doc_id=f"{source_type}:{file_path.stem}",
            source_type=source_type,
            title=meta.get("title", file_path.stem),
            author=meta.get("author"),
            date=meta.get("last_updated"),
            text=body,
            source_path=file_path,
        ))
    return documents


def read_meeting_notes(folder: Path) -> list[dict]:
    documents = []
    for file_path in sorted(folder.glob("*.txt")):
        date, topic, presenter = file_path.stem.split("_")
        documents.append(make_document(
            doc_id=f"note:{file_path.stem}",
            source_type="meeting_note",
            title=topic.replace("-", " "),
            author=presenter,
            date=date,
            text=file_path.read_text(encoding="utf-8").strip(),
            source_path=file_path,
        ))
    return documents


def write_jsonl(records: list[dict], file_path: Path) -> None:
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as f:
        for record in records:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")


def main() -> None:
    documents = []
    documents += read_tickets(RAW_DIR / "jira_tickets.json")
    documents += read_markdown_folder(RAW_DIR / "wiki", "wiki")
    documents += read_markdown_folder(RAW_DIR / "runbooks", "runbook")
    documents += read_meeting_notes(RAW_DIR / "meeting_notes")

    output_file = STAGING_DIR / "documents.jsonl"
    write_jsonl(documents, output_file)

    counts = Counter(doc["source_type"] for doc in documents)
    print(f"Ingested {len(documents)} documents into {output_file.relative_to(PROJECT_ROOT)}")
    for source_type, count in counts.items():
        print(f"  {source_type:<13} {count}")


if __name__ == "__main__":
    main()