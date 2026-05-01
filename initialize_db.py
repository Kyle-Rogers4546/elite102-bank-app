import sqlite3

DB_NAME = 'accounts.db'


def initialize_database():
    connection = sqlite3.connect(DB_NAME)
    print("Connected to the database.")
    cursor = connection.cursor()
    print("Cursor created.")
    # Create a sample table
    print("Creating table if it does not exist...")
    cursor.execute('''
            CREATE TABLE IF NOT EXISTS bankAccounts
            (id integer primary key, 
            name text,
            balance integer)
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS transactions
            (id integer primary key, 
            account_id integer,
            account_name text, 
            amount float,
            date DEFAULT CURRENT_TIMESTAMP)
    ''')

    print("Table created.")

    # Commit the changes and close the connection
    print("Committing changes and closing the connection...")
    connection.commit()
    connection.close()


initialize_database()
