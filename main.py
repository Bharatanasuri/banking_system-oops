while True:
    print("\nNew User?")
    print("1. Create New Account")
    print("2. Login")
    print("3. Exit")

    o = input("Select one option: ")

    if o == "1":
        from Register import Register
        Register(
            n=input("Enter Your Name: "),
            acn=input("Enter Your Account Number: "),
            mn=input("Enter Your Mobile Number: "),
            p=int(input("Enter Your PIN: ")),
            cp=int(input("Confirm Your PIN: ")),
            b=float(input("Enter the amount to deposit: "))
        )

    elif o == "2":
        from Login import Login
        Login(
            lacn=input("Enter Your Account Number: "),
            lp=int(input("Enter Your PIN: "))
        )

    elif o == "3":
        print("Thank you for using our bank 🙏")
        break   # ✅ exits loop properly

    else:
        print("Invalid option, please try again.")