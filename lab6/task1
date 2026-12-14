class DraftComputer:
    components: list[str] = []

    def __init__(self, name):
        self.name = name


first = DraftComputer("Учебный ПК")
second = DraftComputer("Сервер")
first.components.append("SSD")
print(first.components)
print(second.components)
print(first.components is second.components)




class DraftComputerFixed:
    def __init__(self, name: str):
        self.name = name
        self.components: list[str] = []


first = DraftComputerFixed("Учебный ПК")
second = DraftComputerFixed("Сервер")

first.components.append("SSD")

print(first.components)
print(second.components)
print(first.components is second.components)

alias = first
alias.components.append("RAM 16GB")


print(first.components)
print(alias.components)
print(second.components)
print(first is alias)
print(first.components is second.components)