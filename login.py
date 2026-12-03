username=input("Enter the username:")
password=input("Enter password:")
if username=="admin":
    if password=="12345":
        print("login successful")
    else:
        print("invalid password")
else:
    print("invalid username")
