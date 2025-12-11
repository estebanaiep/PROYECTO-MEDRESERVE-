# This script creates the SQLite database file and initial tables and an admin user.
import sqlite3
import os
db_path = os.path.join(os.path.dirname(__file__), 'instance', 'medreserve.db')
os.makedirs(os.path.dirname(db_path), exist_ok=True)
conn = sqlite3.connect(db_path)
c = conn.cursor()
# create tables
c.execute('''CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT NOT NULL UNIQUE,
    name TEXT,
    role TEXT DEFAULT 'patient',
    password TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)''')
c.execute('''CREATE TABLE IF NOT EXISTS professionals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    specialty TEXT,
    availability TEXT
)''')
c.execute('''CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER,
    professional_id INTEGER,
    date TEXT,
    time TEXT,
    status TEXT DEFAULT 'scheduled',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    notes TEXT,
    FOREIGN KEY(patient_id) REFERENCES users(id),
    FOREIGN KEY(professional_id) REFERENCES professionals(id)
)''')
# insert default admin if not exists
c.execute("SELECT id FROM users WHERE email = ?", ('admin@clinic.local',))
if not c.fetchone():
    c.execute("INSERT INTO users (email, name, role, password) VALUES (?,?,?,?)",
              ('admin@clinic.local','Admin','admin','admin123'))
    conn.commit()
    print('Admin creado: admin@clinic.local / admin123')
else:
    print('Admin ya existe.')
conn.close()