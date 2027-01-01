import sqlite3
from datetime import datetime

DB_NAME = "database.db"


def init_db():
    """Создаёт таблицы, если их ещё нет."""
    db = sqlite3.connect(DB_NAME)
    c = db.cursor()

    c.execute("""CREATE TABLE IF NOT EXISTS results (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        username TEXT,
        result TEXT,
        created_at TEXT
    )""")

    c.execute("""CREATE TABLE IF NOT EXISTS professions (
        key TEXT PRIMARY KEY,
        name TEXT,
        why TEXT
    )""")

    # Заполняем справочник профессий (если ещё пусто)
    professions = [
        (
            "analyst",
            "Аналитик",
            "Тебе нравится находить закономерности в данных и понимать, почему что-то работает именно так.",
        ),
        (
            "product",
            "Продакт-менеджер",
            "Ты любишь придумывать идеи, улучшать продукт и думать о пользователях.",
        ),
        (
            "project",
            "Проджект-менеджер",
            "Тебе хорошо даётся планирование, сроки и координация людей.",
        ),
        (
            "sales",
            "Менеджер по продажам в IT",
            "Ты умеешь общаться с людьми, убеждать и договариваться.",
        ),
    ]

    c.executemany(
        "INSERT OR IGNORE INTO professions (key, name, why) VALUES (?, ?, ?)",
        professions,
    )

    db.commit()
    db.close()


def save_result(user_id: int, username: str, result: str):
    """Сохраняет результат прохождения теста."""
    db = sqlite3.connect(DB_NAME)
    c = db.cursor()
    c.execute(
        "INSERT INTO results (user_id, username, result, created_at) VALUES (?, ?, ?, ?)",
        (user_id, username, result, datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
    )
    db.commit()
    db.close()


def get_profession(result: str):
    """Возвращает (название, объяснение) для ключа профессии."""
    db = sqlite3.connect(DB_NAME)
    c = db.cursor()
    c.execute("SELECT name, why FROM professions WHERE key = ?", (result,))
    row = c.fetchone()
    db.close()
    return row  # (name, why) или None


def get_stats():
    """Возвращает список (ключ, количество) по всем результатам."""
    db = sqlite3.connect(DB_NAME)
    c = db.cursor()
    c.execute("SELECT result, COUNT(*) FROM results GROUP BY result")
    rows = c.fetchall()
    db.close()
    return rows
