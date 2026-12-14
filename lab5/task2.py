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