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

