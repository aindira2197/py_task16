class Order:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def show_order(self):
        print("Buyurtmalar:")
        for item in self.items:
            print(item)

o = Order()

o.add_item("Lavash")
o.add_item("Burger")

o.show_order()
