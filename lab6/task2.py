class DraftComputerFixed:
    def __init__(self, name: str):
        self.name = name
        self.components: list[str] = []

    def add_component(self, component: str) -> None:
        self.components.append(component)


first = DraftComputerFixed("Учебный ПК")
second = DraftComputerFixed("Сервер")


first.add_component("SSD")


DraftComputerFixed.add_component(second, "SSD")

print(first.components)
print(second.components)






first = DraftComputerFixed("Учебный ПК")
second = DraftComputerFixed("Сервер")
first.add_component("SSD")

print("До добавления room")
print(first.__dict__)
print( second.__dict__)


first.room = "204"  

print("\nПосле добавления room")
print(first.__dict__)
print(second.__dict__)
print(hasattr(second, "room"))






first = DraftComputerFixed("Учебный ПК")
first.add_component("SSD")


saved = first.components


first.add_component("RAM 16GB")
print(saved)


saved.append("GPU")
print(first.components)
print(saved is first.components)