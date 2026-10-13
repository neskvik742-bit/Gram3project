from dataclasses import dataclass



@dataclass
class Product:
    id: int
    name: str
    price: float
    stock: int


class Cart:
    def __init__(self):
        self.items = {}

    def add(self, product, quantity):
        if quantity <= 0:
            print("Кількість повинна бути більшою за 0.")
            return

        current = self.items.get(product.id, 0)

        if current + quantity > product.stock:
            print("Недостатньо товару на складі!")
            return

        self.items[product.id] = current + quantity
        print("Товар додано до кошика.")

    def remove(self, product_id):
        if product_id in self.items:
            del self.items[product_id]
            print("Товар видалено з кошика.")
        else:
            print("Товару немає в кошику.")

    def show(self, products):
        if not self.items:
            print("Кошик порожній.")
            return

        total = 0

        for product_id, quantity in self.items.items():
            product = next(
                (p for p in products if p.id == product_id), None
            )

            if product:
                cost = product.price * quantity
                total += cost
                print(
                    f"{product.name} x {quantity} = "
                    f"{cost:.2f} грн"
                )

        print(f"Загальна сума: {total:.2f} грн")

    def checkout(self, products):
        if not self.items:
            print("Кошик порожній.")
            return

        for product_id, quantity in self.items.items():
            product = next(
                (p for p in products if p.id == product_id), None
            )

            if product is None or quantity > product.stock:
                print("Недостатньо товару. Покупку скасовано.")
                return

        total = 0

        for product_id, quantity in self.items.items():
            product = next(
                p for p in products if p.id == product_id
            )

            total += product.price * quantity
            product.stock -= quantity

        print(f"Покупку успішно оформлено!")
        print(f"До сплати: {total:.2f} грн")

        self.items.clear()


class Store:
    def __init__(self):
        self.products = [
            Product(1, "Ноутбук", 25999.99, 5),
            Product(2, "Мишка", 499.50, 20),
            Product(3, "Клавіатура", 1299.00, 10),
            Product(4, "Навушники", 899.99, 15),
            Product(5, "Монітор", 6499.90, 7),
        ]

        self.cart = Cart()

    def show_catalog(self):
        print("\n===== КАТАЛОГ ТОВАРІВ =====")

        # Лямбда-функція: сортування за ціною
        products = sorted(
            self.products,
            key=lambda product: product.price
        )

        for product in products:
            print(
                f"ID: {product.id} | "
                f"{product.name} | "
                f"{product.price:.2f} грн | "
                f"Залишок: {product.stock} шт."
            )

    def show_stock(self):
        print("\n===== ЗАЛИШКИ НА СКЛАДІ =====")

        for product in self.products:
            print(f"{product.name}: {product.stock} шт.")

    def admin_login(self):
        password = input("Введіть пароль адміністратора: ")

        if password == "admin123":
            print("Вхід успішний!")
            self.show_stock()
        else:
            print("Неправильний пароль!")

    def run(self):
        while True:
            print("""
========== МІНІМАГАЗИН ==========
1. Переглянути каталог
2. Додати товар у кошик
3. Переглянути кошик
4. Видалити товар із кошика
5. Купити товари
6. Увійти як адміністратор
0. Вихід
================================
""")

            choice = input("Ваш вибір: ")

            if choice == "1":
                self.show_catalog()

            elif choice == "2":
                self.show_catalog()

                try:
                    product_id = int(input("Введіть ID товару: "))
                    quantity = int(input("Введіть кількість: "))

                    product = next(
                        (
                            p for p in self.products
                            if p.id == product_id
                        ),
                        None
                    )

                    if product:
                        self.cart.add(product, quantity)
                    else:
                        print("Товар не знайдено!")

                except ValueError:
                    print("Помилка! Введіть ціле число.")

            elif choice == "3":
                self.cart.show(self.products)

            elif choice == "4":
                try:
                    product_id = int(
                        input("ID товару для видалення: ")
                    )
                    self.cart.remove(product_id)

                except ValueError:
                    print("Введіть коректний ID.")

            elif choice == "5":
                self.cart.checkout(self.products)

            elif choice == "6":
                self.admin_login()

            elif choice == "0":
                print("Дякуємо за покупку!")
                break

            else:
                print("Невірний пункт меню!")


if __name__ == "__main__":
    store = Store()
    store.run()