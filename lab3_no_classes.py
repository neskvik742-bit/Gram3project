# Лаба 3: міні магазин в консолі (без класів)

ADMIN_PASSWORD = "admin"

# Каталог: id -> {назва, ціна, залишок}
catalog = {
    1: {"name": "Хліб", "price": 25.50, "stock": 10},
    2: {"name": "Молоко", "price": 42.00, "stock": 8},
    3: {"name": "Сир", "price": 180.99, "stock": 5},
    4: {"name": "Яблука (кг)", "price": 35.20, "stock": 20},
}

# Кошик: id -> кількість
cart = {}

# Лямбда: ціна у форматі ххх.хх грн
format_price = lambda p: f"{p:.2f} грн"

# Лямбда: сума кошика
cart_total = lambda: sum(map(lambda pid: catalog[pid]["price"] * cart[pid], cart))


def ask_id():
    text = input("Введіть id товару: ")
    return int(text) if text.isdigit() else -1


def show_catalog():
    print("\n--- Каталог ---")
    # Лямбда для сортування за ціною
    for pid, p in sorted(catalog.items(), key=lambda item: item[1]["price"]):
        print(f"{pid}. {p['name']} - {format_price(p['price'])}")


def show_cart():
    print("\n--- Кошик ---")
    if not cart:
        print("Кошик порожній")
        return
    for pid, qty in cart.items():
        p = catalog[pid]
        print(f"{p['name']} x{qty} = {format_price(p['price'] * qty)}")
    print("Разом:", format_price(cart_total()))


def add_to_cart():
    pid = ask_id()
    if pid in catalog and cart.get(pid, 0) < catalog[pid]["stock"]:
        cart[pid] = cart.get(pid, 0) + 1
        print("Додано в кошик")
    else:
        print("Не вдалося додати (немає товару або закінчився залишок)")


def remove_from_cart():
    pid = ask_id()
    if pid in cart:
        cart[pid] -= 1
        if cart[pid] == 0:
            del cart[pid]
        print("Видалено")
    else:
        print("Такого товару в кошику немає")


def buy():
    if not cart:
        print("Кошик порожній")
        return
    total = cart_total()
    for pid, qty in cart.items():
        catalog[pid]["stock"] -= qty  # зменшуємо залишок
    cart.clear()
    print("Покупку здійснено! Сплачено:", format_price(total))


def admin_mode():
    if input("Пароль адміністратора: ") != ADMIN_PASSWORD:
        print("Невірний пароль!")
        return
    print("\n--- Залишки (адмін) ---")
    for p in catalog.values():
        print(f"{p['name']}: {p['stock']} шт.")


def main():
    # Меню: пункт -> функція
    actions = {
        "1": show_catalog,
        "2": add_to_cart,
        "3": remove_from_cart,
        "4": show_cart,
        "5": buy,
        "6": admin_mode,
    }
    while True:
        print("\n1-Каталог 2-Додати в кошик 3-Видалити з кошика "
              "4-Кошик 5-Купити 6-Адмін 0-Вихід")
        choice = input("Ваш вибір: ")
        if choice == "0":
            print("До побачення!")
            break
        actions.get(choice, lambda: print("Невірний пункт меню"))()


main()
