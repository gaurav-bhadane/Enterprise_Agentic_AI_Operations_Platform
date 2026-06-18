from database.db import get_connection


def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS incidents (
        id INTEGER PRIMARY KEY,
        job_name TEXT,
        error_message TEXT,
        root_cause TEXT,
        healing_action TEXT,
        status TEXT
    )
    """)

    conn.commit()
    conn.close()

def save_incident(
    state
):

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO incidents
        (
            job_name,
            error_message,
            root_cause,
            healing_action,
            status
        )
        VALUES (?, ?, ?, ?, ?)
        """,
        (
            state["job_name"],
            state["error_message"],
            state["root_cause"],
            state["healing_action"],
            state["final_status"]
        )
    )

    conn.commit()

    conn.close()

def get_all_incidents():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM incidents"
    )

    rows = cursor.fetchall()

    conn.close()

    return rows