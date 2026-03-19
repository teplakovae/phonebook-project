import psycopg2
import os

def get_db():
    host = os.getenv('DB_HOST', 'localhost')
    user = os.getenv('DB_USER', 'postgres')
    password = os.getenv('DB_PASSWORD', 'postgres')
    dbname = os.getenv('DB_NAME', 'phonebook')
    
    conn = psycopg2.connect(
        host=host,
        user=user,
        password=password,
        dbname=dbname
    )
    return conn

def get_all_contacts():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, first_name, last_name, phone FROM contacts ORDER BY last_name")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

def add_contact(first_name, last_name, phone):
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO contacts (first_name, last_name, phone) VALUES (%s, %s, %s)",
        (first_name, last_name, phone)
    )
    conn.commit()
    cur.close()
    conn.close()

def get_contact(id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, first_name, last_name, phone FROM contacts WHERE id = %s", (id,))
    row = cur.fetchone()
    cur.close()
    conn.close()
    return row

def update_contact(id, first_name, last_name, phone):
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "UPDATE contacts SET first_name = %s, last_name = %s, phone = %s WHERE id = %s",
        (first_name, last_name, phone, id)
    )
    conn.commit()
    cur.close()
    conn.close()

def delete_contact(id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM contacts WHERE id = %s", (id,))
    conn.commit()
    cur.close()
    conn.close()
