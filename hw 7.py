import logging

logging.basicConfig(
    filename="calc.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)

logging.info("Program has started!")

try:
    a = int(input("a: "))
    op = input("op: ").strip()
    b = int(input("b: "))

    logging.info(f"Отримано вхідні дані: a={a}, op={op!r}, b={b}")

    if op == "/":
        result = a / b
        print(f"{a}/{b}={result:.2f}")
        logging.info(f"Успішне ділення: {result:.2f}")
    elif op == "*":
        result = a * b
        print(f"{a}x{b}={result}")
        logging.info(f"Успішне множення: {result}")
    else:
        msg = f"Невідома операція: {op!r}"
        print(msg)
        logging.warning(msg)

except ZeroDivisionError as e:
    msg = f"Ділення на 0. Виняток: {e}"
    print("Ділення на 0.")
    logging.error(msg)

except ValueError as e:
    msg = f"Невірний тип даних. Виняток: {e}"
    print("Невірний тип даних.")
    logging.error(msg)

except Exception as e:
    msg = f"Непередбачена помилка. Виняток: {e}"
    print("Сталася непередбачена помилка.")
    logging.error(msg)

logging.info("Program has finished!")