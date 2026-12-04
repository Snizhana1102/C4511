name = input("Введіть ваше ім'я: ")
age = input("Введіть ваш вік: ")

print(f"Привіт {name}, тобі {age}!")

age = int(input("Введіть ваш вік: "))
if age > 18:
    print("Вхід дозволено!")
else:
    print("Вхід заборонено!")

import random

secret = random.randint(1, 10)
attempts = 3

while attempts > 0:
    guess = int(input("Вгадайте число від 1 до 10: "))

    if guess == secret:
        print("Вітаю! Ви вгадали!")
        break
    elif guess > secret:
        print("Менше")
    else:
        print("Більше")

    attempts -= 1
else:
    print(f"Спроби закінчилися. Було загадано число {secret}.")



