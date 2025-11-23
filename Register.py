from queue import Queue
import threading
import time

class Register:
    def __init__(self,id):
        self.id = None
        self.register_open=None
        self.set_id(id)
        self.Queue= Queue()
        self.open_register()


    def set_id(self,id):
        if isinstance(id,int):
            self.id=id
        else:
            raise TypeError

    def add_customer_queue(self, customer):
        if isinstance(customer, customer):
            self.Queue.put(customer)


    def process_customer(self):
        if not self.Queue.empty():
            customer = self.Queue.get()
            for item in customer.items:
                customer.finished_items.append(item)
                time.sleep(1)

            customer.empty_items()

    def open_register(self):
        self.register_open=True

    def close_register(self):
        self.register_open=False

    def size_queue(self):
        return self.Queue.qsize()