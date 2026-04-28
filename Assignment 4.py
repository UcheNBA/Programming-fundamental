def login_system(username, password, is_verified, attempts):
    if attempts >= 3:
        print("Account Locked") 

    elif username == "" or password == "":
        print("Invalid Input")

    elif username != "admin" or password != 1234:
        print("Incorrect Credentials")

    elif is_verified == False:
        print("Please verify your account")
    
    else:
        print("Login Successful")


login_system("admin", 1234, True, 2)
login_system("Ikpa", 1234, True, 3)
login_system("Chukwuemeka", 1254, False, 8)