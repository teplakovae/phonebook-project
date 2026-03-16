import psycopg2
import os
from contextlib import contextmanager

DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql://phonebook_user:phonebook_pass@localhost:5432/phonebook')

@contextmanager
def get_db_connection():
    conn = psycopg2.connect(DATABASE_URL)
    try:
        yield conn
    finally:
        conn.close()

def init_db():
    """Initialize database"""
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT 1 FROM contacts LIMIT 1")
            conn.commit()

# === CRUD operations ===

def add_contact(first_name, last_name, phone, patronymic=None, note=None):
    """Add new contact"""
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                INSERT INTO contacts (first_name, last_name, patronymic, phone, note)
                VALUES (%s, %s, %s, %s, %s)
                RETURNING id
            """, (first_name, last_name, patronymic, phone, note))
            contact_id = cur.fetchone()[0]
            conn.commit()
            return contact_id

def get_all_contacts():
    """Get all contacts"""
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, first_name, last_name, patronymic, phone, note, 
                       to_char(created_at, 'DD.MM.YYYY HH24:MI') as created
                FROM contacts 
                ORDER BY last_name, first_name
            """)
            return cur.fetchall()

def get_contact(contact_id):
    """Get contact by ID"""
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, first_name, last_name, patronymic, phone, note
                FROM contacts WHERE id = %s
            """, (contact_id,))
            return cur.fetchone()

def update_contact(contact_id, first_name, last_name, phone, patronymic=None, note=None):
    """Update contact"""
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                UPDATE contacts 
                SET first_name = %s, last_name = %s, patronymic = %s, 
                    phone = %s, note = %s, updated_at = CURRENT_TIMESTAMP
                WHERE id = %s
            """, (first_name, last_name, patronymic, phone, note, contact_id))
            conn.commit()
            return cur.rowcount > 0

def delete_contact(contact_id):
    """Delete contact"""
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("DELETE FROM contacts WHERE id = %s", (contact_id,))
            conn.commit()
            return cur.rowcount > 0

def search_contacts(query):
    """Search contacts by name or phone"""
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT id, first_name, last_name, patronymic, phone, note
                FROM contacts 
                WHERE first_name ILIKE %s 
                   OR last_name ILIKE %s 
                   OR patronymic ILIKE %s
                   OR phone LIKE %s
                ORDER BY last_name, first_name
            """, (f'%{query}%', f'%{query}%', f'%{query}%', f'%{query}%'))
            return cur.fetchall()
