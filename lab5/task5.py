def test_move_single_matching_request() -> None:
  """1. Подходит одна запись: она исчезла из первого списка и появилась во втором."""
  req1: Request = {"title": "Установка", "tags": {"python", "dependencies"}}
  req2: Request = {"title": "Медленный API", "tags": {"python", "backend"}}
  source: list[Request] = [req1, req2]
  destination: list[Request] = []

  move_requests(source, destination, {"python", "backend"})

  assert source == [req1]
  assert destination == [req2]


def test_move_multiple_consecutive_requests() -> None:
  """2. Подходят несколько записей подряд: все они перенесены в исходном порядке."""
  req1: Request = {"title": "База данных", "tags": {"python", "backend", "sql"}}
  req2: Request = {"title": "Кэш", "tags": {"python", "backend", "redis"}}
  req3: Request = {"title": "Верстка", "tags": {"frontend"}}
  source: list[Request] = [req1, req2, req3]
  destination: list[Request] = []

  move_requests(source, destination, {"python", "backend"})

  assert source == [req3]
  assert destination == [req1, req2]


def test_move_no_matching_requests() -> None:
  """3. Не подходит ни одна запись: списки остались прежними."""
  req1: Request = {"title": "Установка", "tags": {"python"}}
  req2: Request = {"title": "Логи", "tags": {"backend"}}
  dst_req: Request = {"title": "Архив", "tags": {"done"}}
  source: list[Request] = [req1, req2]
  destination: list[Request] = [dst_req]

  move_requests(source, destination, {"python", "backend"})

  assert source == [req1, req2]
  assert destination == [dst_req]


def test_move_from_empty_source() -> None:
  """4. Первый список пуст: функция не вызывает ошибку и возвращает второй список."""
  dst_req: Request = {"title": "Логи", "tags": {"backend"}}
  source: list[Request] = []
  destination: list[Request] = [dst_req]

  result = move_requests(source, destination, {"python"})

  assert source == []
  assert destination == [dst_req]
  assert result == [dst_req]


def test_move_preserves_existing_destination() -> None:
  """5. Во втором списке уже есть записи: они сохранились в начале + проверка result is destination."""
  req1: Request = {"title": "Установка", "tags": {"python"}}
  req2: Request = {"title": "Медленный API", "tags": {"python", "backend"}}
  dst_req: Request = {"title": "Логи", "tags": {"backend"}}
  source: list[Request] = [req1, req2]
  destination: list[Request] = [dst_req]

  result = move_requests(source, destination, {"python", "backend"})

  assert source == [req1]
  assert destination == [dst_req, req2]
  assert result is destination


def test_move_empty_required_tags() -> None:
  """6. Особый случай варианта: пустое множество обязательных тегов (переносятся все заявки)."""
  req1: Request = {"title": "Задача 1", "tags": {"ui"}}
  req2: Request = {"title": "Задача 2", "tags": set()}
  source: list[Request] = [req1, req2]
  destination: list[Request] = []

  move_requests(source, destination, set())

  assert source == []
  assert destination == [req1, req2]


test_move_single_matching_request()
test_move_multiple_consecutive_requests()
test_move_no_matching_requests()
test_move_from_empty_source()
test_move_preserves_existing_destination()
test_move_empty_required_tags()