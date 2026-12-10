class Inventory:
    def __init__(self):
        # Dictionary mapping item_id -> {"item_name": ..., "stock_count": ..., "price": ...}
        self.items = {}

    def add_item(self, item_id, item_name, stock_count, price):
        if item_id in self.items:
            print(f"Item ID '{item_id}' already exists. Use update_item() instead.")
            return

        self.items[item_id] = {
            "item_name": item_name,
            "stock_count": stock_count,
            "price": price,
        }
        print(f"Added {item_name} (ID: {item_id}).")

    def update_item(self, item_id, stock_count=None, price=None):
        if item_id not in self.items:
            print(f"Item ID '{item_id}' not found.")
            return

        if stock_count is not None:
            self.items[item_id]["stock_count"] = stock_count
        if price is not None:
            self.items[item_id]["price"] = price

        print(f"Updated item '{item_id}'.")

    def check_item_details(self, item_id):
        if item_id not in self.items:
            print(f"Item ID '{item_id}' not found.")
            return

        item = self.items[item_id]
        print(
            f"\nID: {item_id} | Name: {item['item_name']} | "
            f"Stock: {item['stock_count']} | Price: ${item['price']:.2f}"
        )



inventory = Inventory()


inventory.add_item("I101", "Wireless Mouse", 25, 18.99)
inventory.add_item("I102", "Mechanical Keyboard", 12, 65.00)
inventory.add_item("I103", "USB-C Hub", 40, 24.50)


inventory.check_item_details("I101")
inventory.check_item_details("I102")


inventory.update_item("I101", stock_count=20, price=17.50)
inventory.update_item("I102", stock_count=8)  # Updates stock only, keeps existing price


inventory.check_item_details("I101")
inventory.check_item_details("I102")