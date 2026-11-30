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