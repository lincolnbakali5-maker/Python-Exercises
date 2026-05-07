User = {
    "name": "lincoln",
    "password": "liamm takunda"
}

username = str(input("enter you name: "))
password = str(input("Enter your password: "))

def login(username, password):
    if username == User["name"] and password == User["password"]:
        print(f"Succesful, {username}!")
    else:
       if username != User["name"] :
        print("Invalid Username")
       if password != User["password"] : 
          print("Invalid password")
login(username, password)           

