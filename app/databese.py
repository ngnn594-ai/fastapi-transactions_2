import sqlite3 as sq


DB_NAME = 'data.db'

def get_connection():
    conn = sq.connect(DB_NAME)
    conn.row_factory = sq.Row

    return conn

def init_db():
    with get_connection() as conn:
        conn.execute('''CREATE TABLE IF NOT EXISTS transactions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        type TEXT , 
        amount FLOAT , 
        category TEXT , 
        date DATE , 
        comment TEXT
        )
        ''')

def get_transactions(filters=None):


    query = "SELECT * FROM transactions WHERE 1=1"
    params = []
    if not filters is None:
        if filters.category:
            query += " AND category = ?"
            params.append(filters.category)

        if filters.date_from:
            query += " AND date >= ?"
            params.append(filters.date_from)

        if filters.date_to:
            query += " AND date <= ?"
            params.append(filters.date_to)

    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(query, params)
        return cursor.fetchall()


def get_transaction_id(transaction_id: int):
    with get_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('''SELECT * FROM transactions WHERE id = ?''', (transaction_id,))

        return cursor.fetchone()

def create_transaction(transaction):
    with get_connection() as conn:
        conn.execute(
            """
            INSERT INTO transactions(type, amount, category, date, comment)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                transaction.type,
                transaction.amount,
                transaction.category,
                transaction.date,
                transaction.comment
            )
        )
        conn.commit()


def delete(transaction_id):
    with get_connection() as conn:
        conn.execute('''DELETE FROM transactions WHERE id = ?''', (transaction_id,))
        conn.commit()



def patch(transaction_id, transaction):
    with get_connection() as conn:
        conn.execute(
            f'''UPDATE transactions SET
            {', '.join(f"{k}=?" for k in transaction)}
            WHERE id = ?''',
            (*transaction.values(), transaction_id)
        )

        conn.commit()

def stats():
    with get_connection() as conn:
        conn = conn.cursor()
        row = conn.execute("""
                SELECT
                    COALESCE(SUM(CASE WHEN type='income' THEN amount END), 0) AS totalIncome,
                    COALESCE(SUM(CASE WHEN type='expense' THEN amount END), 0) AS totalExpense
                FROM transactions
            """).fetchone()

        return {
            "totalIncome": row["totalIncome"],
            "totalExpense": row["totalExpense"],
            "balance": row["totalIncome"] - row["totalExpense"]
        }

def transaction_exists(transaction):
    with get_connection() as conn:
        cursor = conn.execute(
            """
            SELECT 1
            FROM transactions
            WHERE type = ?
              AND amount = ?
              AND category = ?
              AND date = ?
              AND comment = ?
            """,
            (
                transaction.type,
                transaction.amount,
                transaction.category,
                transaction.date,
                transaction.comment,
            ),
        )

        return cursor.fetchone() is not None