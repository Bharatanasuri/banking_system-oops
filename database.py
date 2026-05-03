import mysql.connector

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "Bharat@2003",
    database = "bank_db"
)

cur = conn.cursor()
cur.execute("""
            create table if not exists bank(Name varchar(50), Account_Number varchar(25), Mobile_number varchar(16), Pin int, Balance float)
            """
)
conn.commit()
