import sqlite3


def connect_db():

    conn = sqlite3.connect(
        "captions.db",
        check_same_thread=False
    )

    return conn


conn = connect_db()

cursor = conn.cursor()


def create_table():

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS captions(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            image_name TEXT,
            caption TEXT
        )
        """
    )

    conn.commit()


def insert_caption(
    image_name,
    caption
):

    cursor.execute(
        """
        INSERT INTO captions(
            image_name,
            caption
        )
        VALUES (?, ?)
        """,
        (
            image_name,
            caption
        )
    )

    conn.commit()


def get_all_captions():

    cursor.execute(
        """
        SELECT * FROM captions
        """
    )

    return cursor.fetchall()