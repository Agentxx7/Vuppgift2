class CartItem:
    def __init__(self, id, name, price, amount_in_cart):
        self.id = id
        self.name = name
        self.price = price
        self.amount_in_cart = amount_in_cart


class ShoppingCart:
    def __init__(self, inventory):
        self.inventory = inventory
        self.items = []

    def add_inventory_item(self, item, amount):
        if not self.inventory.has_stock(item.id, amount):
            return

        self.items.append(
            CartItem(
                id=item.id,
                name=item.name,
                price=item.price,
                amount_in_cart=amount,
            )
        )
