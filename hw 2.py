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


start = int(input("Введіть початкове число: "))
end = int(input("Введіть кінцеве число: "))
for i in range(start, end + 1):
    print(i)


n = int(input("Введіть число n: "))
for i in range(n, 0, -1):
    if i % 2 == 0:
        print(i, end=" ")
print()



n = int(input("Введіть число n: "))
factorial = 1

for i in range(1, n + 1):
    factorial *= i
print(f"Факторіал {n}! = {factorial}")



score = int(input("Введіть кількість балів (0-100): "))
if score < 0 or score > 100:
    print("Некоректна кількість балів")
elif score <= 49:
    print("незадовільно")
elif score <= 69:
    print("задовільно")
elif score <= 89:
    print("добре")
else:
    print("відмінно")





a = float(input("Введіть перше число (a): "))
b = float(input("Введіть друге число (b): "))
op = input("Введіть дію (+, -, *, /): ")
if op == "+":
    print("Результат:", a + b)
elif op == "-":
    print("Результат:", a - b)
elif op == "*":
    print("Результат:", a * b)
elif op == "/":
    if b == 0:
        print("Ділення на нуль")
    else:
        print("Результат:", a / b)
else:
    print("Невідома дія")