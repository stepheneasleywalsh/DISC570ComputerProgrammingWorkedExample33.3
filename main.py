import os

if os.path.exists("personalinfo.csv"):
    print("Welcome")
else:
    print("Thank you for installing me. Please enter your information.")
    name = input("Name: ")
    email = input("Email: ")
    age = input("Age: ")

    f = open("personalinfo.csv", "w")
    f.write(name + "\n")
    f.write(email + "\n")
    f.write(age)
    f.close()