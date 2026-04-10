attempts = 0
password = "airways"
while attempts < 4:
    guess = input("enterpass word:")
    if guess == password:
        print("logged in")
        break
    attempts += 1
else:
       print("locked out")