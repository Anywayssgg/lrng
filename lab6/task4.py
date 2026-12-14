class Computer:


    def __init__(self, name: str, memory_gb: int) -> None:
        self._name: str = self._validate_text(name, "Имя компьютера")
        self.memory_gb = memory_gb
        self._components: list[str] = []

    @staticmethod
    def _validate_text(value: object, field_name: str) -> str:
        if not isinstance(value, str):
            raise TypeError(f"{field_name} должно быть строкой (str).")
        normalized = value.strip()
        if not normalized:
            raise ValueError(f"{field_name} не может быть пустым или состоять только из пробелов.")
        return normalized

    @property
    def name(self) -> str:
        return self._name

    @property
    def memory_gb(self) -> int:
        return self._memory_gb

    @memory_gb.setter
    def memory_gb(self, value: int) -> None:
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Объём памяти должен быть целым числом (int), но не bool.")
        if value <= 0:
            raise ValueError("Объём памяти должен быть положительным числом (> 0).")
        self._memory_gb = value

    @property
    def components(self) -> tuple[str, ...]:
        return tuple(self._components)

    def add_component(self, component: str) -> None:
        normalized = self._validate_text(component, "Название компонента")
        self._components.append(normalized)

    def replace_component(self, old: str, new: str) -> int:
        normalized_old = self._validate_text(old, "Старое название компонента")
        normalized_new = self._validate_text(new, "Новое название компонента")

        count = self._components.count(normalized_old)
        if count == 0 or normalized_old == normalized_new:
            return count

        for index, item in enumerate(self._components):
            if item == normalized_old:
                self._components[index] = normalized_new

        return count

    def __str__(self) -> str:
        return f"{self._name}: {self._memory_gb} ГБ, компонентов: {len(self._components)}"

    def __len__(self) -> int:
        return len(self._components)

    def __getitem__(self, index: int) -> str:
        if isinstance(index, bool) or not isinstance(index, int):
            raise TypeError("Индекс должен быть целым числом (int).")
        return self._components[index]


def test_computer() -> None:
    """Стандартный тест работы класса Computer и замены компонентов."""
    # Создаём компьютер и проверяем базовые свойства
    pc = Computer("  Рабочий ПК  ", 16)
    assert pc.name == "Рабочий ПК"
    assert pc.memory_gb == 16
    assert pc.components == ()
    assert len(pc) == 0
    assert str(pc) == "Рабочий ПК: 16 ГБ, компонентов: 0"

    # Добавляем компоненты
    pc.add_component("HDD")
    pc.add_component("HDD 1 TB")
    pc.add_component("RAM 16GB")
    pc.add_component("HDD")

    # Проверяем список, длину и обращение по индексу
    assert pc.components == ("HDD", "HDD 1 TB", "RAM 16GB", "HDD")
    assert len(pc) == 4
    assert pc[0] == "HDD"
    assert pc[2] == "RAM 16GB"
    assert pc[-1] == "HDD"

    # Меняем объём памяти
    pc.memory_gb = 32
    assert pc.memory_gb == 32
    assert str(pc) == "Рабочий ПК: 32 ГБ, компонентов: 4"

    # Проверяем замену компонентов (метод варианта)
    count = pc.replace_component("HDD", "NVMe SSD")
    assert count == 2
    assert pc.components == ("NVMe SSD", "HDD 1 TB", "RAM 16GB", "NVMe SSD")



test_computer()
print("Тест пройден")