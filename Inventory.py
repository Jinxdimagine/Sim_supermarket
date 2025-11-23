from Item import Item


class Inventory:
    def __init__(self):
        self.items = {}
        self.quantity_items=self.items.__sizeof__()

    def add_item(self,item):
        if isinstance(item,Item):
            if self.quantity_items>=0:
                self.items[f'p{self.quantity_items+1}']=item

