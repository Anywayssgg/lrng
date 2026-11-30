from typing import TypedDict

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







def total_price(price, /, quantity=1, *, discount=0):
  return price * quantity * (1 - discount / 100)


def sum_prices(*prices):
  return sum(prices)


def product_card(name, **fields):
  return {"name": name, **fields}





"""
Имя: move_requests
Сигнатура: move_requests(source: list[Request], destination: list[Request], required_tags: set[str]) ->
-> list[Request]
Что получает: список заявок source, список destination и множество обязательных
 тегов required_tags (множество строк).
Что возвращает: изменённый список destination, дополненный заявками, у
 которых множество tags содержит все теги из required_tags.
Пример:
  До: source = [a, b], destination = [c], required_tags = {"python", "backend"}
      (где a = {"title": "Установка", "tags": {"python", "dependencies"}},
           b = {"title": "Медленный API", "tags": {"python", "backend"}},
           c = {"title": "Логи", "tags": {"backend"}})
  После: move_requests(source, destination, required_tags) -> [c, b], при этом source == [a], destination == [c, b].
Меняет ли переданные данные: да, изменяет оба списка на 
месте (удаляет подходящие заявки из source и добавляет их в конец destination с сохранением порядка).
Ошибка: если required_tags не является множеством (set) или содержит
 нестроковый элемент, вызывает TypeError.
"""





class Request(TypedDict):
  title: str
  tags: set[str]


def move_requests( source: list[Request], destination: list[Request], required_tags: set[str],) -> list[Request]:

  remaining: list[Request] = []

  for req in source:

    if required_tags.issubset(req["tags"]):
      destination.append(req)
    else:
      remaining.append(req)

  source[:] = remaining
  return destination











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



assert total_price(250, 4) == 1000

assert total_price(200, quantity=3, discount=25) == 450

assert sum_prices(15, 35, 50, 100) == 200

assert product_card("Клавиатура", price=1500, mechanical=True) == {
    "name": "Клавиатура",
    "price": 1500,
    "mechanical": True,
}

# total_price(price=100)

# total_price(100, 2, 10)




a: Request = {"title": "Установка", "tags": {"python", "dependencies"}}
b: Request = {"title": "Медленный API", "tags": {"python", "backend"}}
c: Request = {"title": "Логи", "tags": {"backend"}}
source: list[Request] = [a, b]
destination: list[Request] = [c]
required_tags = {"python", "backend"}

result = move_requests(source, destination, required_tags)

assert source == [a]
assert destination == [c, b]
assert result is destination




req_1: Request = {"title": "Задача 1", "tags": {"ui"}}
req_2: Request = {"title": "Задача 2", "tags": set()}
src_empty_tags: list[Request] = [req_1, req_2]
dst_empty_tags: list[Request] = []

res_empty = move_requests(src_empty_tags, dst_empty_tags, set())

assert src_empty_tags == []
assert dst_empty_tags == [req_1, req_2]
assert res_empty is dst_empty_tags





