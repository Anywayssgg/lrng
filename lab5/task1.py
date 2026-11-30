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