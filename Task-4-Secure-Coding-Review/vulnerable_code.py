import os

print("========== LOGIN SYSTEM ==========")

username = input("Enter Username: ")
password = input("Enter Password: ")

# Hardcoded credentials (Vulnerability)
admin_username = "admin"
admin_password = "admin123"

if username == admin_username and password == admin_password:

    print("\nLogin Successful")

    host = input("\nEnter host to ping: ")

    # Command Injection Vulnerability
    os.system("ping -c 2 " + host)

else:
    print("Invalid Username or Password")
