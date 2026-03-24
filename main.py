users = {
    "admin": "1234",
    "david": "pass123"
}

attempts = 3

while attempts > 0:
    print("\n=== Login ===")
    username = input("Username: ")
    password = input("Password: ")

    if username in users and users[username] == password:
        print("Login successful!")
        break
    else:
        attempts -= 1
        print("Invalid credentials. Attempts left:", attempts)

if attempts == 0:
    print("Account locked. Too many failed attempts.")