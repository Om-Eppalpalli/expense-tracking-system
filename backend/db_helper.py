import mysql.connector
from contextlib import contextmanager
from logging_setup import setup_logger


logger = setup_logger('db_helper')


@contextmanager
def get_db_cursor(commit=False):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="codebasics_expense_manager"
    )

    cursor = connection.cursor(dictionary=True)
    yield cursor
    if commit:
        connection.commit()
    cursor.close()
    connection.close()


def fetch_expenses_for_date(expense_date):
    logger.info(f"fetch_expenses_for_date called with {expense_date}")
    with get_db_cursor() as cursor:
        cursor.execute("SELECT * FROM expenses WHERE expense_date = %s", (expense_date,))
        expenses = cursor.fetchall()
        return expenses


def delete_expenses_for_date(expense_date):
    logger.info(f"delete_expenses_for_date called with {expense_date}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM expenses WHERE expense_date = %s", (expense_date,))


def insert_expense(expense_date, amount, category, notes):
    logger.info(f"insert_expense called with date: {expense_date}, amount: {amount}, category: {category}, notes: {notes}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO expenses (expense_date, amount, category, notes) VALUES (%s, %s, %s, %s)",
            (expense_date, amount, category, notes)
        )


def fetch_expense_summary(start_date, end_date):
    logger.info(f"fetch_expense_summary called with start: {start_date} end: {end_date}")
    with get_db_cursor() as cursor:
        cursor.execute(
            '''SELECT category, SUM(amount) as total
               FROM expenses WHERE expense_date
               BETWEEN %s and %s
               GROUP BY category;''',
            (start_date, end_date)
        )
        data = cursor.fetchall()
        return data


def fetch_expense_summary_monthwise():
    logger.info(f"fetch_expense_summary_monthwise called")
    with get_db_cursor() as cursor:
        cursor.execute(
            '''WITH RECURSIVE months AS (
                SELECT DATE_FORMAT(CURDATE(), '%Y-01-01') AS first_day
                UNION ALL
                SELECT DATE_ADD(first_day, INTERVAL 1 MONTH)
                FROM months
                WHERE first_day < DATE_FORMAT(CURDATE(), '%Y-12-01')
            )
            SELECT
                DATE_FORMAT(m.first_day, '%b-%y') AS month_label,
                IFNULL(SUM(e.amount), 0) AS total
            FROM months m
            LEFT JOIN expenses e ON DATE_FORMAT(e.expense_date, '%Y-%m') = DATE_FORMAT(m.first_day, '%Y-%m')
            GROUP BY m.first_day
            ORDER BY m.first_day;'''
        )
        data = cursor.fetchall()
        return data


if __name__ == "__main__":
    expenses = fetch_expenses_for_date("2024-09-30")
    print(expenses)
    # delete_expenses_for_date("2024-08-25")
    summary = fetch_expense_summary("2024-08-01", "2024-08-05")
    for record in summary:
        print(record)
