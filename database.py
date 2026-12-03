
import sqlite3
from datetime import datetime

DB_NAME = "leadpilot.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_database():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            company TEXT,
            role TEXT,
            industry TEXT,
            company_size INTEGER,
            score INTEGER,
            priority TEXT,
            status TEXT DEFAULT 'New',
            outreach TEXT,
            created_at TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_lead(
    name,
    company,
    role,
    industry,
    company_size,
    score,
    priority,
    outreach
):
    conn = get_connection()

    conn.execute("""
        INSERT INTO leads (
            name,
            company,
            role,
            industry,
            company_size,
            score,
            priority,
            outreach,
            created_at
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        name,
        company,
        role,
        industry,
        company_size,
        score,
        priority,
        outreach,
        datetime.now().isoformat(timespec="seconds")
    ))

    conn.commit()
    conn.close()


def get_all_leads():
    conn = get_connection()

    rows = conn.execute("""
        SELECT
            id, name, company, role, industry,
            company_size, score, priority,
            status, outreach, created_at
        FROM leads
        ORDER BY id DESC
    """).fetchall()

    conn.close()

    columns = [
        "ID", "Name", "Company", "Role", "Industry",
        "Company Size", "Score", "Priority",
        "Status", "Outreach", "Created At"
    ]

    import pandas as pd
    return pd.DataFrame(rows, columns=columns)


def update_lead_status(lead_id, status):
    conn = get_connection()

    conn.execute("""
        UPDATE leads
        SET status = ?
        WHERE id = ?
    """, (status, lead_id))

    conn.commit()
    conn.close()


def delete_lead(lead_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM leads WHERE id = ?",
        (lead_id,)
    )

    # Check whether any prospects remain
    remaining = cursor.execute(
        "SELECT COUNT(*) FROM leads"
    ).fetchone()[0]

    # Reset ID sequence only when all prospects are deleted
    if remaining == 0:
        cursor.execute(
            "DELETE FROM sqlite_sequence WHERE name = 'leads'"
        )

    conn.commit()
    conn.close()
