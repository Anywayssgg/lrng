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