import random

alfabet="+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

n = int(input("Введите длину пароля: "))
password=''

for i in range(n):
    password+=random.choice(alfabet)

print("Ваш пароль:", password)

