import subprocess
import getpass

print("========== SECURE LOGIN ==========")

USERNAME = "admin"

password = getpass.getpass("Enter Password: ")

if password == "StrongPassword123!":

    print("Login Successful")

    host = input("Enter Host: ")

    subprocess.run(
        ["ping", "-c", "2", host],
        check=False
    )

else:
    print("Invalid Password")

