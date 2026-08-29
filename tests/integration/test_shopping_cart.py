import pytest

from src.inventory import Inventory, InventoryItem
from src.shopping_cart import ShoppingCart


@pytest.mark.integration
def test_cannot_add_more_items_than_inventory_has_in_stock():
    inventory = Inventory()
    keyboard = InventoryItem(
        id=1,
        name="Keyboard",
        price=500,
        amount_in_stock=2,
    )
    inventory.add_item(keyboard)
    cart = ShoppingCart(inventory)

    cart.add_inventory_item(keyboard, amount=3)

    assert cart.items == []


@pytest.mark.integration
def test_can_add_items_when_inventory_has_enough_in_stock():
    inventory = Inventory()
    keyboard = InventoryItem(
        id=1,
        name="Keyboard",
        price=500,
        amount_in_stock=5,
    )
    inventory.add_item(keyboard)
    cart = ShoppingCart(inventory)

    cart.add_inventory_item(keyboard, amount=2)

    assert len(cart.items) == 1
    assert cart.items[0].id == keyboard.id
    assert cart.items[0].amount_in_cart == 2
