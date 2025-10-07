import sqlite3
import json
from models.order import Order

class OrderRepository:
    def __init__(self):
        self.db = sqlite3.connect("loja.db")
        self.c = self.db.cursor()
        self.c.execute("""CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY, 
            customer TEXT, 
            items TEXT, 
            total REAL, 
            status TEXT, 
            date TEXT, 
            type TEXT)""")
        self.db.commit()

    def save(self, order: Order):
        items_json = json.dumps([item.__dict__ for item in order.items])
        self.c.execute("INSERT INTO orders (id, customer, items, total, status, date, type) VALUES (?, ?, ?, ?, ?, ?, ?)",
                       (order.id, order.customer_name, items_json, order.total, order.status, order.date, order.customer_type))
        self.db.commit()

    def get_by_id(self, order_id):
        self.c.execute("SELECT * FROM orders WHERE id=?", (order_id,))
        return self.c.fetchone()

    def update_status(self, order_id, status):
        self.c.execute("UPDATE orders SET status=? WHERE id=?", (status, order_id))
        self.db.commit()

    def list_all(self):
        self.c.execute("SELECT * FROM orders")
        return self.c.fetchall()

    def list_customers(self):
        self.c.execute("SELECT DISTINCT customer, type FROM orders")
        return self.c.fetchall()

    def close(self):
        self.db.close()
