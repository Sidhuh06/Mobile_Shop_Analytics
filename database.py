import sqlite3

def get_connection():
    return sqlite3.connect("mobile_shop.db", check_same_thread=False)

def create_tables():
    conn = get_connection()
    c = conn.cursor()

    # TRANSACTIONS
    c.execute('''
    CREATE TABLE IF NOT EXISTS transactions (
        txn_id INTEGER PRIMARY KEY AUTOINCREMENT,
        date_time TEXT,
        total_amount REAL,
        payment_method TEXT
    )
    ''')

    # ITEMS
    c.execute('''
    CREATE TABLE IF NOT EXISTS transaction_items (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        txn_id INTEGER,
        item_name TEXT,
        category TEXT,
        price REAL,
        quantity INTEGER,
        FOREIGN KEY(txn_id) REFERENCES transactions(txn_id)
    )
    ''')
  
    conn.commit()
    conn.close()