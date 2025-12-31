import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "saas.db")

conn = sqlite3.connect(DB_PATH, check_same_thread=False)
cursor = conn.cursor()

cursor.execute("PRAGMA journal_mode=WAL;")
cursor.execute("PRAGMA synchronous=NORMAL;")

cursor.executescript("""
CREATE TABLE IF NOT EXISTS tenants (
  tenant_id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT,
  primary_color TEXT,
  created_at TEXT
);

CREATE TABLE IF NOT EXISTS users (
  user_id INTEGER PRIMARY KEY AUTOINCREMENT,
  tenant_id INTEGER,
  email TEXT,
  password_hash TEXT,
  role TEXT
);

CREATE TABLE IF NOT EXISTS categorias (
  categoria_id INTEGER PRIMARY KEY AUTOINCREMENT,
  tenant_id INTEGER,
  nome TEXT,
  tipo TEXT -- Fixa / Variável
);

CREATE TABLE IF NOT EXISTS subcategorias (
  subcategoria_id INTEGER PRIMARY KEY AUTOINCREMENT,
  tenant_id INTEGER,
  categoria_id INTEGER,
  nome TEXT
);

CREATE TABLE IF NOT EXISTS receitas (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  tenant_id INTEGER,
  data TEXT,
  mes_ano TEXT,
  fonte TEXT,
  tipo TEXT,
  valor REAL
);

CREATE TABLE IF NOT EXISTS despesas (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  tenant_id INTEGER,
  data TEXT,
  mes_ano TEXT,
  categoria_id INTEGER,
  subcategoria_id INTEGER,
  valor REAL
);

CREATE TABLE IF NOT EXISTS metas_categoria (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  tenant_id INTEGER,
  categoria_id INTEGER,
  percentual_max REAL
);
""")

conn.commit()
