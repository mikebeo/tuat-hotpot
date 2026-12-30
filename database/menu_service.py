
from database.connection import get_connection


def menu_data():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT m.*, c.name AS category
            FROM menu_items m
            JOIN categories c ON c.id = m.category_id
            WHERE m.available = 1
            ORDER BY c.id, m.name
        """).fetchall()

        return [dict(row) for row in rows]


def categories():
    from database.connection import query_all

    rows = query_all("SELECT * FROM categories ORDER BY id")
    return [dict(row) for row in rows]


def add_menu_item(category_id, name, description, price):
    from database.connection import execute

    return execute(
        """INSERT INTO menu_items
        (category_id, name, description, price)
        VALUES (?, ?, ?, ?)""",
        (category_id, name, description, price)
    )
