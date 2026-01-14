login = input("create your login: ")
password = input("create your password: ")

if len(password) < 8:
    print("min 8 symbols")
    exit()
auth_login = input("enter your login: ")
auth_password = input("enter your login: ")

if auth_login != login and auth_password != password:
    print("uncorrect data")
    exit()