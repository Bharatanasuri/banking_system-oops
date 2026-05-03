class Login:
    def __init__(self, lacn, lp):
        from database import conn, cur

        cur.execute(
            "SELECT * FROM bank WHERE Account_Number=%s AND Pin=%s",
            (lacn, lp)
        )

        user = cur.fetchone() 

        if user:
            print(f"Welcome {user[0]}")

            from dashboard import Dashb
            Dashb(user)   

        else:
            print("Invalid login credentials")