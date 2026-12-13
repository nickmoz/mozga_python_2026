class Product:

  def __init__(self, code, name, price):
    self.code = code
    self.name = name
    self.price = price

class Payment:

  def payment(self, price):
    paid = 0

      while paid < price:
        amount = float(input("Payment: "))
        paid += amount

class Maintenance:

  def __init__(self):
    self.pin = "0000"

  def recharge(self):
    pin = input("PIN: ")

  if pin == self.pin:
    print("Machine successfully recharged")
  else:
    print("Incorrect PIN")

class VendingMachine:

  def __init__(self):
    self.products = [
      product(10, "Water Still", 0.5),
      product(11, "Water Sparkling", 0.7),
      product(12, "Cola", 1.6),
      product(13, "Cola Light", 1.6),
      product(14, "PySnickers 30g", 3.5),
      product(15, "PyLays 55g", 3.8)
    ]

    self.payment = Payment()
    self.maintenance = Maintenance()

  def view_products

print("VENDING MACHINE")
[]
