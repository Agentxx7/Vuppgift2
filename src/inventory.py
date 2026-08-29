class InventoryItem:
    def __init__(self, id, name, price, amount_in_stock):
        self.id = id
        self.name = name
        self.price = price
        self.amount_in_stock = amount_in_stock


class Inventory:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def find_item(self, item_id):
        for item in self.items:
            if item.id == item_id:
                return item
        return None

    def has_stock(self, item_id, amount):
        item = self.find_item(item_id)
        return item is not None and amount <= item.amount_in_stock
