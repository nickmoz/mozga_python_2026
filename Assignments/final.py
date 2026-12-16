class Product:

    def __init__(self, code, name, price, quantity):
        self.code = code
        self.name = name
        self.price = price
        self.quantity = quantity


class Maintenance:

    def recharge(self, products):
        pin = input("PIN: ")

        if len(pin) == 4:
            for product in products:
                product.quantity = 10
            print("Machine successfully recharged")
        else:
            print("Invalid PIN")


class Order:

    def order(self, products):
        code = int(input("PRODUCT CODE: "))

        for product in products:
            if product.code == code:
                if product.quantity <= 0:
                    print("ERROR. Product is out of stock.")
                    return
                else:
                    product.quantity -= 1

                print(f"PRICE: {product.price}")
                Payment().cash(product.price)
                print("ORDER COMPLETED")
                return


class Payment:

    def cash(self, price):
        paid = 0
        allowed = [0.1, 0.2, 0.5, 1.0, 2.0, 5.0, 10.0]

        while paid < price:
            coins = float(input("Pay: "))

            if coins in allowed:
                paid += coins
                print("You have paid: ", paid)
            else:
                print(
                    "ERROR. The banknotes you have entered are not accepted by the machine.")

        if paid > price:
            change = paid - price
            print("Take your change: ", change)

        print("THANK YOU!")


class ViewProducts:

    def view_products(self, products):
        print("===PRODUCTS===")

        for product in products:
            print(product.code, product.name, product.price, product.quantity)


class VendingMachine:

    def __init__(self):
        self.products = [
            Product(10, "Water Still", 0.5, 10),
            Product(11, "Water Sparkling", 0.7, 10),
            Product(12, "Cola", 1.6, 10),
            Product(13, "Cola Light", 1.6, 10),
            Product(14, "PySnickers 30g", 3.5, 10),
            Product(15, "PyLays 55g", 3.8, 10)
        ]

    def view_products(self):
        ViewProducts().view_products(self.products)

    def maintenance(self):
        Maintenance().recharge(self.products)

    def order(self):
        Order().order(self.products)

    def menu(self):
        while True:
            print("===VENDING MACHINE===")
            print("1. View Products")
            print("2. Order")
            print("3. Maintenance")
            print("0. Exit")
            choice = input("SELECT: ")

            if choice == "1":
                self.view_products()
            elif choice == "2":
                self.order()
            elif choice == "3":
                self.maintenance()
            elif choice == "0":
                print("GOODBYE!")
                break
            else:
                print("Error. Selection does not exist.")


machine = VendingMachine()
machine.menu()
