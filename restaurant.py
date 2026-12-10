class Restaurant:
    def __init__(self):
        self.menu_items = {}
       
        self.book_table = []
     
        self.customer_orders = []

    def add_item_to_menu(self, item, price):
        self.menu_items[item] = price

    def book_tables(self, table_number):
        if table_number not in self.book_table:
            self.book_table.append(table_number)
        else:
            print(f"Table {table_number} is already booked.")

    def customer_order(self, table_number, order):
        order_details = {"table_number": table_number, "order": order}
        self.customer_orders.append(order_details)

    def print_menu_items(self):
        print("\n--- MENU ---")
        for item, price in self.menu_items.items():
            print(f"{item}: ${price:.2f}")

    def print_table_reservations(self):
        print("\n--- TABLE RESERVATIONS ---")
        for table in self.book_table:
            print(f"Table {table}")

    def print_customer_orders(self):
        print("\n--- CUSTOMER ORDERS ---")
        for order in self.customer_orders:
            print(f"Table {order['table_number']}: {order['order']}")



restaurant = Restaurant()

 

restaurant.add_item_to_menu("Grilled Tilapia", 14.50)
restaurant.add_item_to_menu("Beef Burger", 11.00)
restaurant.add_item_to_menu("Passion Juice", 4.00)


restaurant.book_tables(1)
restaurant.book_tables(4)
restaurant.book_tables(7)


restaurant.customer_order(1, ["Grilled Tilapia", "Passion Juice"])
restaurant.customer_order(4, ["Beef Burger"])


restaurant.print_menu_items()
restaurant.print_table_reservations()
restaurant.print_customer_orders()