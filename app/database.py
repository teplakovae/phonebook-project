import psycopg2
import os

def get_db():
    return psycopg2.connect(
        host=os.getenv('DB_HOST', 'localhost'),
        user=os.getenv('DB_USER', 'postgres'),
        password=os.getenv('DB_PASSWORD', 'postgres'),
        dbname=os.getenv('DB_NAME', 'phonebook')
    )

def get_all():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, first_name, last_name, patronymic, phone, note FROM contacts ORDER BY last_name")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

def add(first_name, last_name, phone, patronymic=None, note=None):
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO contacts (first_name, last_name, patronymic, phone, note) VALUES (%s, %s, %s, %s, %s)",
        (first_name, last_name, patronymic, phone, note)
    )
    conn.commit()
    cur.close()
    conn.close()

def get_one(id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, first_name, last_name, patronymic, phone, note FROM contacts WHERE id = %s", (id,))
    row = cur.fetchone()
    cur.close()
    conn.close()
    return row

def update(id, first_name, last_name, phone, patronymic=None, note=None):
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "UPDATE contacts SET first_name=%s, last_name=%s, patronymic=%s, phone=%s, note=%s WHERE id=%s",
        (first_name, last_name, patronymic, phone, note, id)
    )
    conn.commit()
    cur.close()
    conn.close()

def delete(id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM contacts WHERE id = %s", (id,))
    conn.commit()
    cur.close()
    conn.close()

def search(q):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        SELECT id, first_name, last_name, patronymic, phone, note FROM contacts 
        WHERE first_name ILIKE %s OR last_name ILIKE %s OR patronymic ILIKE %s OR phone LIKE %s
        ORDER BY last_name
    """, (f'%{q}%', f'%{q}%', f'%{q}%', f'%{q}%'))
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows
