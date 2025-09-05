import sqlite3

# Function to set up the database
def setup_database():
    # Connect to the SQLite database
    conn = sqlite3.connect('bookstore.db')
    cursor = conn.cursor()

    # TODO: Write SQL to create the Customers table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Customers (
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT, 
    name TEXT NOT NULL, 
    email TEXT NOT NULL
    )
    ''')

    # TODO: Write SQL to create the Books table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Books (
    book_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    category TEXT NOT NULL,
    price REAL NOT NULL,
    year_published INTEGER NOT NULL
    )
    ''')

    # TODO: Write SQL to create the Purchases table
    cursor.execute('''CREATE TABLE IF NOT EXISTS Purchases (
    purchase_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER NOT NULL,
    book_id INTEGER NOT NULL,
    purchase_date TEXT NOT NULL,
    FOREIGN KEY (customer_id) REFERENCES Customers(customer_id),
    FOREIGN KEY (book_id) REFERENCES Books(book_id)
    )
    ''')

    # Commit changes and close the connection
    conn.commit()
    conn.close()
    print("Database and tables created successfully.")

# Function to populate the database
def populate_database():
    # connect to the SQLite database
    conn = sqlite3.connect('bookstore.db')
    cursor = conn.cursor()

    # TODO: Write SQL to insert data into the Customers table
    cursor.execute('''INSERT INTO Customers (name, email) VALUES (
    'Alice Cooper', 
    'alice@example.com'
    )
    ''')
    cursor.execute('''INSERT INTO Customers (name, email) VALUES (
    'Bob harris', 
    'bob@example.com'
    )
    ''')
    cursor.execute('''INSERT INTO Customers (name, email) VALUES (
    'Eve Johnson', 
    'eve@example.com'
    )
    ''')



    # TODO: Write SQL to insert data into the Books table
    cursor.execute('''INSERT INTO Books (title, category, price, year_published) VALUES (
    'The Great Gatsby',
    'Fiction',
    10.99,
    1925
    )
    ''')
    cursor.execute('''INSERT INTO Books (title, category, price, year_published) VALUES (
    'A Brief History of Time',
    'Science',
    15.00,
    1988
    )
    ''')
    cursor.execute('''INSERT INTO Books (title, category, price, year_published) VALUES (
    '1984',
    'Fiction',
    12.99,
    1949
    )
    ''')

    # TODO: Write SQL to insert data into the Purchases table
    cursor.execute('''INSERT INTO Purchases (customer_id, book_id, purchase_date) VALUES (
    1,
    1,
    '01-08-2024'
    )
    ''')
    cursor.execute('''INSERT INTO Purchases (customer_id, book_id, purchase_date) VALUES (
    2,
    2,
    '02-08-2024'
    )
    ''')
    cursor.execute('''INSERT INTO Purchases (customer_id, book_id, purchase_date) VALUES (
    3,
    3,
    '03-08-2024'
    )
    ''')

    # Commit the changes and close the connection
    conn.commit()
    conn.close()
    print("Data inserted successfully into Customers, Books, and Purchases tables.")

# Main function to run the program
def main():
    setup_database()
    populate_database()

# Run the program
if __name__ == '__main__':
    main()
