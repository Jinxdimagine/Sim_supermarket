from Item import Item
class Customer:
    def __init__(self,items,id):
        self.id = None
        self.items = None
        self.finished_items = None
        self.set_items(items)
        self.finished_items =[]
        self.set_id(id)


    def set_items(self,items):
        if isinstance(items,list):
            self.items=items
        else:
            self.items=[items]


    def set_id(self,id):
        if isinstance(id,int):
            self.id=id
        else:
            raise TypeError

    def add_item(self,item):
        if isinstance(item,Item):
            self.items.append(item)
        else:
            raise TypeError

    def empty_items(self):
        self.items=None