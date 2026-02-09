import random
element =  "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
l = int(input("Dammi la lunghezza della password:"))
password = ""

for i in range(1):
    password += random.choice(element)

print(password)