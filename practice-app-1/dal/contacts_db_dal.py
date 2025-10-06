import sqlite3

def get_db_connection():
    return sqlite3.connect("contacts.db")

def retrieve_contacts():
    sql = "SELECT name, contact_no FROM contacts"
    cnn = get_db_connection()
    cursor = cnn.execute(sql)
    result = {
        "contacts": []
    }

    for row in cursor:
        result.get("contacts").append({
            "name": row[0],
            "contact_no": row[1]
        })

    return result