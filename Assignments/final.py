class Product:

  def __init__(self, code, name, price):
    self.code = code
    self.name = name
    self.price = price


class Maintenance:

  def recharge(self):
    pin = input("PIN: ")

  if len(pin) == 4:
    print("Machine successfully recharged")
  else:
    print("Invalid PIN")


class Order:

class Payment:

class ViewProducts:

  def view_products(self):
    print("===PRODUCTS===")

    for product in self.products:
      print(product.code, product.name, product.price)


class VendingMachine:

  def __init__(self):
    self.products = [
      Product(10, "Water Still", 0.5),
      Product(11, "Water Sparkling", 0.7),
      Product(12, "Cola", 1.6),
      Product(13, "Cola Light", 1.6),
      Product(14, "PySnickers 30g", 3.5),
      Product(15, "PyLays 55g", 3.8)
    ]

  def menu(self):
    while True:
      print("===VENDING MACHINE===")
      print("1. View Products")
      print("2. Order")
      print("3. Maintenance")
      choice = input("SELECT: ")

      if choice == "1":
        self.view_products()
      elif choice == "2":
        self.order()
      elif choice == "3":
        self.maintenance()
      else:
        print("Error. Selection does not exist.")
