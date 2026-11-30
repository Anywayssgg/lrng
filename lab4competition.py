"""

import time

start = time.perf_counter()
st = set()
a = 1
for i in range(a):      
    st.add(i)
lst = []

for _ in range(100_000):
    lst.append(st.copy()) 

for i in range(100_000):
    pass


st1 = set()
for i in range(a):
    st1.add(i)
lst.append(st1.copy())     


lst.pop(a-1)


if lst[len(lst)-1] in lst:
    print("найден")
else:
    print("не найден")
end = time.perf_counter()

#print(f"выполнено за {end-start}")
"""



import time

start = time.perf_counter()
lst = []

for i in range(50_000):
    d = {i: i}
    lst = [d] + lst
print(lst)

for x in lst:
    pass

lst.pop(0)

target = dict(lst[len(lst) - 1])
found = False
for item in list(lst):
    if dict(item) == dict(target):
        found = True

if found:
    print("найден")
else:
    print("не найден")

end = time.perf_counter()
print(f"выполнено за {end - start}")