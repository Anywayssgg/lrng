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