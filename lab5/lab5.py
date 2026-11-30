def modify_list(lst):
  lst.append(4) 
  print(
      f"Внутри функции: значение = {lst}, id = {id(lst)}\n"
  )


def modify_string(s):
  s = s + " мир"
  print(
      f"Внутри функции: значение = '{s}', id = {id(s)}\n"
  )


def modify_number(n):
  n = n + 100 
  print(
      f"Внутри функции: значение = {n}, id = {id(n)}\n"
  )

my_list = [1, 2, 3]
print(f"До вызова: значение = {my_list}, id = {id(my_list)}\n")
modify_list(my_list)
print(f"После вызова: значение = {my_list}, id = {id(my_list)}\n")

my_str = "Привет"
print(f"До вызова: значение = '{my_str}', id = {id(my_str)}\n")
modify_string(my_str)
print(f"После вызова: значение = '{my_str}', id = {id(my_str)}\n")

my_num = 500
print(f"До вызова: значение = {my_num}, id = {id(my_num)}\n")
modify_number(my_num)
print(f"После вызова: значение = {my_num}, id = {id(my_num)}\n")



def total_price(price, /, quantity=1, *, discount=0):
  return price * quantity * (1 - discount / 100)


def sum_prices(*prices):
  return sum(prices)


def product_card(name, **fields):
  return {"name": name, **fields}

assert total_price(100) == 100
assert total_price(100, 3) == 300
assert total_price(100, quantity=2, discount=10) == 180
assert abs(total_price(0.1, 3) - 0.3) < 1e-9

assert sum_prices() == 0
assert sum_prices(25) == 25
assert sum_prices(10, 20, 5) == 35

assert product_card("Кабель") == {"name": "Кабель"}
assert product_card("Кабель", price=100) == {"name": "Кабель", "price": 100}
assert product_card("Мышь", price=500, wireless=True) == {
    "name": "Мышь",
    "price": 500,
    "wireless": True,
}


"""
Имя: total_price
Сигнатура: total_price(price: float | int, /, quantity: int = 1, *, discount: float | int = 0) -> float
Что получает: неотрицательную цену price (только позиционно), положительное целое количество quantity и скидку discount от 0 до 100 (только по имени).
Что возвращает: итоговую стоимость покупки с учётом количества и скидки.
Пример: total_price(100, quantity=2, discount=10) -> 180.0
Меняет ли переданные данные: нет (списки не используются).

Имя: sum_prices
Сигнатура: sum_prices(*prices: float | int) -> float | int
Что получает: произвольное количество цен (чисел).
Что возвращает: сумму переданных цен (или 0, если аргументы не переданы).
Пример: sum_prices(10, 20, 5) -> 35
Меняет ли переданные данные: нет.

Имя: product_card
Сигнатура: product_card(name: str, **fields) -> dict
Что получает: название товара name и произвольные именованные поля fields.
Что возвращает: новый словарь с ключом "name" и всеми переданными полями.
Пример: product_card("Кабель", price=100) -> {"name": "Кабель", "price": 100}
Меняет ли переданные данные: нет.
"""