correct_username = "python"
correct_password = "rules"
attempts = 0

while attempts < 5:
    username = input("Enter username here: ")
    password = input("Enter password here: ")

    if username == correct_username and password == correct_password:
        print("Welcome.")
        break
    else:
        attempts += 1
        print("You've put wrong username or password, try again.")
else:
    print("Access denied.")
