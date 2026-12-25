inventory = {}


def add_item(name, quantity):
    inventory[name] = quantity


def remove_item(name):
    del inventory[name]


def update_quantity(name, quantity):
    inventory[name] = quantity

#Использование функций
add_item("Яблоки", 10)
add_item("Груши", 5)
update_quantity("Яблоки", 15)
remove_item("Груши")

print(inventory)