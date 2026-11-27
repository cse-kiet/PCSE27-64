import csv
import io
import json
import re
import sqlite3
from datetime import datetime
from pathlib import Path


DB_PATH = Path(__file__).resolve().parent / "mydatabase.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def ensure_table():
    con = get_connection()
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS Yourmemory(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            time TEXT,
            source TEXT,
            activity TEXT,
            category TEXT,
            content TEXT,
            tags TEXT
        )
    """)

    con.commit()
    con.close()


def normalize_date(value):
    if value is None:
        return ""

    value = str(value).strip()

    if not value:
        return ""

    formats = [
        "%Y-%m-%d",
        "%Y/%m/%d",
        "%d-%m-%Y",
        "%d/%m/%Y",
        "%m/%d/%Y",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%dT%H:%M:%SZ",
    ]

    for fmt in formats:
        try:
            return datetime.strptime(value, fmt).strftime("%Y-%m-%d")
        except ValueError:
            pass

    # ISO timestamp with timezone/fractional seconds
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).strftime("%Y-%m-%d")
    except ValueError:
        return value[:10]


def normalize_time(value):
    if value is None:
        return ""

    value = str(value).strip()

    if not value:
        return ""

    for fmt in ("%H:%M:%S", "%H:%M", "%I:%M %p", "%I:%M:%S %p"):
        try:
            return datetime.strptime(value, fmt).strftime("%H:%M")
        except ValueError:
            pass

    return value


def clean_tags(value):
    if value is None:
        return ""

    if isinstance(value, list):
        return ",".join(str(x).strip() for x in value if str(x).strip())

    text = str(value).strip()
    text = text.replace("#", "")
    text = re.sub(r"[|;]+", ",", text)

    return ",".join(
        part.strip()
        for part in text.split(",")
        if part.strip()
    )


def make_record(date, time, source, activity, category, content, tags):
    return (
        normalize_date(date),
        normalize_time(time),
        str(source or "Imported").strip(),
        str(activity or "Activity").strip(),
        str(category or "Imported").strip(),
        str(content or "").strip(),
        clean_tags(tags),
    )


def normalize_generic_record(obj, default_source="Imported"):
    if not isinstance(obj, dict):
        return None

    # Common field aliases from exported data.
    date = (
        obj.get("date")
        or obj.get("Date")
        or obj.get("timestamp")
        or obj.get("Timestamp")
        or obj.get("datetime")
        or obj.get("time")
    )

    time = obj.get("time") or obj.get("Time")

    source = (
        obj.get("source")
        or obj.get("Source")
        or obj.get("platform")
        or obj.get("Platform")
        or default_source
    )

    activity = (
        obj.get("activity")
        or obj.get("Activity")
        or obj.get("type")
        or obj.get("Type")
        or "Imported activity"
    )

    category = (
        obj.get("category")
        or obj.get("Category")
        or "Imported"
    )

    content = (
        obj.get("content")
        or obj.get("Content")
        or obj.get("title")
        or obj.get("Title")
        or obj.get("text")
        or obj.get("Text")
        or obj.get("description")
        or obj.get("Description")
        or ""
    )

    tags = (
        obj.get("tags")
        or obj.get("Tags")
        or obj.get("tag")
        or ""
    )

    # If timestamp contains both date and time, split it.
    if date and not time:
        raw = str(date)
        if "T" in raw or " " in raw:
            try:
                parsed = datetime.fromisoformat(raw.replace("Z", "+00:00"))
                date = parsed.strftime("%Y-%m-%d")
                time = parsed.strftime("%H:%M")
            except ValueError:
                pass

    return make_record(date, time, source, activity, category, content, tags)


def parse_whatsapp_txt(text):
    records = []

    # WhatsApp exported chat examples:
    # 09/05/2026, 18:30 - Sameer: message
    # [09/05/2026, 18:30:12] Sameer: message
    patterns = [
        re.compile(
            r"^(?P<date>\d{1,2}[/-]\d{1,2}[/-]\d{2,4}),?\s+"
            r"(?P<time>\d{1,2}:\d{2}(?::\d{2})?\s*(?:AM|PM)?)\s*-\s*"
            r"(?P<author>[^:]+):\s*(?P<message>.*)$",
            re.IGNORECASE,
        ),
        re.compile(
            r"^\[(?P<date>\d{1,2}[/-]\d{1,2}[/-]\d{2,4}),?\s+"
            r"(?P<time>\d{1,2}:\d{2}(?::\d{2})?\s*(?:AM|PM)?)\]\s*"
            r"(?P<author>[^:]+):\s*(?P<message>.*)$",
            re.IGNORECASE,
        ),
    ]

    current = None

    for line in text.splitlines():
        line = line.strip("\ufeff")

        match = None
        for pattern in patterns:
            match = pattern.match(line)
            if match:
                break

        if match:
            if current:
                records.append(current)

            current = {
                "date": match.group("date"),
                "time": match.group("time"),
                "source": "WhatsApp",
                "activity": "Chat message",
                "category": "Communication",
                "content": f"{match.group('author').strip()}: {match.group('message').strip()}",
                "tags": "WhatsApp,chat",
            }
        elif current and line:
            current["content"] += " " + line

    if current:
        records.append(current)

    return [
        normalize_generic_record(item, "WhatsApp")
        for item in records
    ]


def parse_json_file(text, source):
    obj = json.loads(text)

    if isinstance(obj, list):
        candidates = obj
    elif isinstance(obj, dict):
        # Try common container keys.
        for key in ("data", "records", "activities", "history", "items", "messages"):
            if isinstance(obj.get(key), list):
                candidates = obj[key]
                break
        else:
            candidates = [obj]
    else:
        candidates = []

    records = []

    for item in candidates:
        record = normalize_generic_record(item, source)
        if record and record[0]:
            records.append(record)

    return records


def parse_csv_file(text, source):
    reader = csv.DictReader(io.StringIO(text))
    records = []

    for row in reader:
        record = normalize_generic_record(row, source)
        if record and record[0]:
            records.append(record)

    return records


def parse_import_file(filename, raw_bytes):
    filename_lower = filename.lower()

    # Text files are treated as WhatsApp exports.
    if filename_lower.endswith(".txt"):
        return parse_whatsapp_txt(raw_bytes.decode("utf-8-sig", errors="replace"))

    text = raw_bytes.decode("utf-8-sig", errors="replace")

    if filename_lower.endswith(".json"):
        source = "Instagram" if "instagram" in filename_lower else "YouTube" if "youtube" in filename_lower else "Imported JSON"
        return parse_json_file(text, source)

    if filename_lower.endswith(".csv"):
        source = "YouTube" if "youtube" in filename_lower else "Imported CSV"
        return parse_csv_file(text, source)

    raise ValueError("Supported formats: .txt, .json, .csv")


def insert_records(records):
    ensure_table()

    if not records:
        return {
            "inserted": 0,
            "duplicates": 0,
            "invalid": 0,
        }

    con = get_connection()
    cur = con.cursor()

    inserted = 0
    duplicates = 0
    invalid = 0

    for record in records:
        if not record or not record[0]:
            invalid += 1
            continue

        date, time, source, activity, category, content, tags = record

        # Duplicate protection based on all meaningful fields.
        cur.execute("""
            SELECT id FROM Yourmemory
            WHERE date = ?
              AND IFNULL(time, '') = ?
              AND IFNULL(source, '') = ?
              AND IFNULL(activity, '') = ?
              AND IFNULL(category, '') = ?
              AND IFNULL(content, '') = ?
              AND IFNULL(tags, '') = ?
            LIMIT 1
        """, record)

        if cur.fetchone():
            duplicates += 1
            continue

        cur.execute("""
            INSERT INTO Yourmemory
            (date, time, source, activity, category, content, tags)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, record)

        inserted += 1

    con.commit()
    con.close()

    return {
        "inserted": inserted,
        "duplicates": duplicates,
        "invalid": invalid,
    }
