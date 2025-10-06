import sqlite3
import json

# Create database and table
conn = sqlite3.connect('contacts.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS contacts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        contact_no TEXT NOT NULL
    )
''')

# Read from JSON and insert into database
with open('contacts.json', 'r') as file:
    data = json.load(file)
    
for contact in data['contacts']:
    cursor.execute('INSERT INTO contacts (name, contact_no) VALUES (?, ?)', 
                   (contact['name'], contact['contact_no']))

conn.commit()
conn.close()
print("Database created successfully with contacts from JSON file")