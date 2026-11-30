from typing import TypedDict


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