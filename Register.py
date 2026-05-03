class Register:
    def __init__(self, n, acn, mn, p, cp, b):
        from database import conn, cur

        cur.execute("""
            CREATE TABLE IF NOT EXISTS bank(
                Name VARCHAR(50),
                Account_Number VARCHAR(25),
                Mobile_number VARCHAR(16),
                Pin INT,
                Balance FLOAT
            )
        """)
        conn.commit()

        if p == cp:

            cur.execute("SELECT * FROM bank WHERE Account_Number=%s", (acn,))
            existing_user = cur.fetchone()

            if existing_user:
                print("Account already exists. Try logging in.")
                return

            
            cur.execute(
                """INSERT INTO bank(Name, Account_Number, Mobile_number, Pin, Balance)
                   VALUES (%s, %s, %s, %s, %s)""",
                (n, acn, mn, p, b)
            )
            conn.commit()

            print("Registration Complete...")

            
            from Login import Login
            Login(
                lacn=int(input("Enter Your Account Number: ")),
                lp=int(input("Enter Your Pin: "))
            )

        else:
            print("Invalid PIN (PIN and Confirm PIN do not match)")