import random

characters = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
password_length = int(input("Panjang password: "))
password = ""

for i in range(password_length):
    password += random.choice(characters)

print (f"Panjang password {password}")

