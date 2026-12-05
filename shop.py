def __init__(self, sku, name, price):
 self.sku = sku
 self.name = name
 self.price = price

def find_by_name(products, text):
 return [p for p in products if text.lower() in p.name.lower()]

class Product:
 def __init__(self, sku, name, price):
  self.sku = sku
  self.name = name
  self.price = price

# print("hello world")
def total(prices):
    return sum(prices)


def count_products(products):
    return len(products) 
percent = max(min(percent, 100), 0)

def total_value(products):
    return sum(p.price for p in products)