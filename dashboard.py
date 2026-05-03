class Dashb:
    def __init__(self, user):
        self.user = list(user)

        from database import cur, conn
        self.cur = cur
        self.conn = conn

        self.menu()

    def menu(self):
        while True:
            print("\n1. Deposit\n2. Withdraw\n3. Balance\n4. Logout")
            option = int(input("Enter Your Option: "))

            if option == 1:
                self.deposit()

            elif option == 2:
                self.withdraw()

            elif option == 3:
                self.check_balance()

            elif option == 4:
                self.logout()
                break 

            else:
                print("Invalid option")

    def deposit(self):
        p = int(input("Enter PIN: "))
        if p == self.user[-2]: 
            dAmt = float(input("Enter deposit amount: "))

            if dAmt > 0:
                self.user[-1] += dAmt   

                q = "UPDATE bank SET Balance=%s WHERE Account_Number=%s AND Pin=%s"
                d = (self.user[-1], self.user[1], self.user[-2])

                self.cur.execute(q, d)
                self.conn.commit()

                print("Amount deposited successfully")
                print("Updated Balance:", self.user[-1])
            else:
                print("Enter valid amount")
        else:
            print("Invalid PIN")

    def withdraw(self):
        p = int(input("Enter PIN: "))
        if p == self.user[-2]:
            iAmt = float(input("Enter withdraw amount: "))

            if iAmt <= 0:
                print("Enter valid amount")

            elif iAmt <= self.user[-1]:
                self.user[-1] -= iAmt

                q = "UPDATE bank SET Balance=%s WHERE Account_Number=%s AND Pin=%s"
                d = (self.user[-1], self.user[1], self.user[-2])

                self.cur.execute(q, d)
                self.conn.commit()

                print("Withdrawal successful")
                print("Remaining Balance:", self.user[-1])

            else:
                print("Insufficient funds")
        else:
            print("Invalid PIN")

    def check_balance(self):
        p = int(input("Enter PIN: "))
        if p == self.user[-2]:
            print("Current Balance:", self.user[-1])
        else:
            print("Invalid PIN")

    def logout(self):
        print("Logging out...")
        print("Thank you for using our bank")

    