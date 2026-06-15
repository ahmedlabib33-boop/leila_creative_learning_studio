import sqlite3
from pathlib import Path
from datetime import datetime, date
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "leila_learning.db"


def connect():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with connect() as conn:
        cur = conn.cursor()
        cur.executescript(
            """
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, age INTEGER, goal TEXT,
                current_level TEXT, created_at TEXT
            );
            CREATE TABLE IF NOT EXISTS modules (
                id INTEGER PRIMARY KEY AUTOINCREMENT, order_no INTEGER, module_name TEXT,
                main_tool TEXT, description TEXT, level TEXT, estimated_days INTEGER, status TEXT
            );
            CREATE TABLE IF NOT EXISTS lessons (
                id INTEGER PRIMARY KEY AUTOINCREMENT, module_id INTEGER, lesson_title TEXT,
                concept TEXT, explanation TEXT, bad_example TEXT, good_example TEXT,
                why_good_is_better TEXT, practice_instruction TEXT, expected_output TEXT,
                difficulty TEXT, status TEXT
            );
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT, module_id INTEGER, lesson_id INTEGER,
                task_title TEXT, task_description TEXT, output_type TEXT, due_date TEXT,
                status TEXT, score REAL, feedback TEXT, created_at TEXT, completed_at TEXT
            );
            CREATE TABLE IF NOT EXISTS portfolio_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, category TEXT, tool_used TEXT,
                description TEXT, file_path TEXT, score REAL, feedback TEXT,
                improvement_notes TEXT, best_work INTEGER DEFAULT 0, added_at TEXT
            );
            CREATE TABLE IF NOT EXISTS evaluations (
                id INTEGER PRIMARY KEY AUTOINCREMENT, portfolio_item_id INTEGER,
                color_score INTEGER, typography_score INTEGER, layout_score INTEGER,
                alignment_score INTEGER, spacing_score INTEGER, creativity_score INTEGER,
                hierarchy_score INTEGER DEFAULT 0, overall_score REAL, strengths TEXT,
                improvements TEXT, next_action TEXT, created_at TEXT
            );
            CREATE TABLE IF NOT EXISTS daily_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT, log_date TEXT, focus_area TEXT,
                minutes_spent INTEGER, completed_tasks INTEGER, mood TEXT, notes TEXT
            );
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY, value TEXT
            );
            """
        )
        conn.commit()


def scalar(query, params=()):
    with connect() as conn:
        return conn.execute(query, params).fetchone()[0]


def table(query, params=()):
    with connect() as conn:
        return pd.read_sql_query(query, conn, params=params)


def execute(query, params=()):
    with connect() as conn:
        conn.execute(query, params)
        conn.commit()


def setting(key, default=""):
    with connect() as conn:
        row = conn.execute("SELECT value FROM settings WHERE key=?", (key,)).fetchone()
        return row["value"] if row else default


def set_setting(key, value):
    execute("INSERT OR REPLACE INTO settings(key,value) VALUES(?,?)", (key, str(value)))


def reset_data():
    with connect() as conn:
        cur = conn.cursor()
        for name in ["students", "modules", "lessons", "tasks", "portfolio_items", "evaluations", "daily_logs", "settings"]:
            cur.execute(f"DELETE FROM {name}")
        conn.commit()


def save_upload(uploaded_file, folder="portfolio"):
    target_dir = ROOT / "exports" / folder
    target_dir.mkdir(parents=True, exist_ok=True)
    safe_name = uploaded_file.name.replace("/", "_").replace("\\", "_")
    path = target_dir / f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{safe_name}"
    path.write_bytes(uploaded_file.getbuffer())
    return str(path)


def add_daily_log(focus_area, minutes_spent, completed_tasks, mood, notes):
    execute(
        "INSERT INTO daily_logs(log_date,focus_area,minutes_spent,completed_tasks,mood,notes) VALUES(?,?,?,?,?,?)",
        (date.today().isoformat(), focus_area, int(minutes_spent), int(completed_tasks), mood, notes),
    )

