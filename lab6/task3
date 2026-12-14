class Computer:
    def __init__(self, name: str, memory_gb: int) -> None:
        self._name = self._validate_text(name, "Имя компьютера")
        self._memory_gb = self._validate_memory(memory_gb)
        self._components: list[str] = []

    def _validate_text(value: object, field_name: str) -> str:
        if not isinstance(value, str):
            raise TypeError(f"{field_name} должно быть строкой (str).")
        normalized = value.strip()
        if not normalized:
            raise ValueError(f"{field_name} не может быть пустым или состоять только из пробелов.")
        return normalized

    _validate_text = staticmethod(_validate_text)

    def _validate_memory(value: object) -> int:
        if isinstance(value, bool) or not isinstance(value, int):
            raise TypeError("Объём памяти должен быть целым числом (int), но не bool.")
        if value <= 0:
            raise ValueError("Объём памяти должен быть положительным числом (> 0).")
        return value

    _validate_memory = staticmethod(_validate_memory)

    def _get_name(self) -> str:
        return self._name

    name = property(_get_name)

    def _get_memory_gb(self) -> int:
        return self._memory_gb

    def _set_memory_gb(self, value: int) -> None:
        self._memory_gb = self._validate_memory(value)

    memory_gb = property(_get_memory_gb, _set_memory_gb)

    def _get_components(self) -> tuple[str, ...]:
        return tuple(self._components)

    components = property(_get_components)

    def add_component(self, component: str) -> None:
        normalized = self._validate_text(component, "Название компонента")
        self._components.append(normalized)

    def __str__(self) -> str:
        return f"{self._name}: {self._memory_gb} ГБ, компонентов: {len(self._components)}"

    def __len__(self) -> int:
        return len(self._components)

    def __getitem__(self, index: int) -> str:
        if isinstance(index, bool) or not isinstance(index, int):
            raise TypeError("Индекс должен быть целым числом (int).")
        return self._components[index]





pc = Computer("  Рабочая станция  ", 32)


print(pc.name)       
print(pc.memory_gb)   
print(str(pc))        


pc.add_component("  CPU Intel i7  ")
pc.add_component("RAM 16GB")
pc.add_component("RAM 16GB")
pc.add_component("SSD 1TB")


print(len(pc))   
print(pc[0])  
print(pc[-1])   
print(pc.components) 


pc.memory_gb = 64
print(str(pc)) 