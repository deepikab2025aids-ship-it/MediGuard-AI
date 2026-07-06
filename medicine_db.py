import sqlite3

conn = sqlite3.connect("medication.db", check_same_thread=False)
cursor = conn.cursor()

def get_medicine_info(medicine_name):

    cursor.execute("""
        SELECT use, side_effect, schedule, timing
        FROM medicines
        WHERE LOWER(medicine_name)=?
    """, (medicine_name.lower(),))

    row = cursor.fetchone()

    if row:
        return {
            "use": row[0],
            "side_effect": row[1],
            "schedule": row[2],
            "timing": row[3]
        }

    return None