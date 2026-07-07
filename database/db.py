import sqlite3


DATABASE_NAME = "database/smart_city.db"


def get_connection():
    return sqlite3.connect(DATABASE_NAME)


def create_table():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS complaints (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        title TEXT NOT NULL,

        description TEXT NOT NULL,

        category TEXT NOT NULL,

        priority TEXT NOT NULL,

        location TEXT NOT NULL,

        latitude REAL,
        longitude REAL,

        image TEXT,

        status TEXT DEFAULT 'Pending',

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    conn.commit()
    conn.close()


def add_complaint(title,description,category,priority,location,latitude,longitude,image):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO complaints
    (title, description, category, priority, location, latitude, longitude, image)

    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        title,
        description,
        category,
        priority,
        location,
        latitude,
        longitude,
        image
    ))

    conn.commit()
    conn.close()


def get_all_complaints():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM complaints ORDER BY id DESC")

    data = cursor.fetchall()

    conn.close()

    return data

def get_statistics():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM complaints")
    total = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM complaints WHERE status='Pending'"
    )
    pending = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM complaints WHERE status='In Progress'"
    )
    in_progress = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM complaints WHERE status='Resolved'"
    )
    resolved = cursor.fetchone()[0]

    conn.close()

    return total, pending, in_progress, resolved
    
def update_status(complaint_id, status):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE complaints SET status=? WHERE id=?",
        (status, complaint_id)
    )

    conn.commit()
    conn.close()