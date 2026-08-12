import random 
import time

elements = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

pass_length = int(input("Introduzca la longitud del password: "))

password = " "

print("Generando password... ")
time.sleep(3)

for i in range(pass_length):
    password += random.choice(elements)
    
print("Su password es: ", password)
