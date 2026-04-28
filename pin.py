correct_pin = "1234"
attempts = 0


while attempts < 3:
    pin = input("Enter your PIN:")

    if pin == "":
        print("You hve to enter pin:")

    elif pin == correct_pin:
        print("Access granted.")
        break
    else:
        attempts += 1
        print(f"Invalid PIN. You have {3 - attempts} attempts left.")

if attempts == 3:
    print("Too many failed attempts. Access denied.")