import pyodbc

CONNECTION_STRING = (
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=RUMANA-LAPPY\\MSSQLSERVER1;'
    'DATABASE=invoice management system;'
    'Trusted_Connection=yes;'
    'TrustServerCertificate=yes;'
)

def get_connection():
    conn = pyodbc.connect(CONNECTION_STRING)
    conn.autocommit = True
    return conn

