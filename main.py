import csv
import random
from datetime import date, timedelta
import sqlite3

# Products
currencies = ["USD", "PLN", "EUR"]
products = {
    "toys": ["Teddy Bear", "Doll"],
    "books": ["Hunger Games", "Maly Ksiaze", "Quo Vadis", "Kamienie na Szaniec"],
    "games": ["Fortnite", "Chess", "Rocket League", "Roblox"], # Free games as well just for convenience
    "food": ["chips", "chocolate", "bread"],
    "electronics": ["Laundry Machine", "Pixel 9", "Iphone 19", "Dualshock 4", "Charger"],
    "furniture": ["bed", "wardrobe", "desk"]
}

all_products = []

for category, items in products.items():
    for name in items:
        all_products.append((category, name))

# Customers
names = ["Anna", "Dawid", "Ewa", "Maciej", "Karol", "Piotr", "Andrzej", "Tomasz", "Ignacy"]
cities = ["Gdansk", "Poznan", "Warsaw", "Cracow", "Katowice"]
segments = ["new", "regular", "VIP"]

class Database:
    def __init__(self, path):
        self.conn = sqlite3.connect(path)
        self.conn.execute("PRAGMA foreign_keys = ON")

    def create_tables(self):
        self.conn.executescript("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY,
                customer_id INTEGER,
                product_id INTEGER,
                quantity INTEGER,
                date TEXT NOT NULL,
                FOREIGN KEY (customer_id) REFERENCES customers(id),
                FOREIGN KEY (product_id) REFERENCES products(id)
            );

            CREATE TABLE IF NOT EXISTS customers (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                city TEXT NOT NULL,
                segment TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY,
                category TEXT NOT NULL,
                name TEXT NOT NULL,
                price REAL,
                currency TEXT NOT NULL
            );
        """)

        self.conn.commit()

db = Database("shop.db")
db.create_tables()

class Product:
    def __init__(self, category, name, price, currency):
        self.category = category
        self.name = name
        self.price = price
        self.currency = currency

    def price_with_tax(self, rate):
        return self.price + self.price * (rate/100)

class Customer:
    def __init__(self, name, city, segment):
        self.name = name
        self.city = city
        self.segment = segment

    def describe(self):
        return f"{self.name}: \n City: {self.city} \n Segment: {self.segment}"

class Order:
    def __init__(self, customer, product, quantity):
        self.customer = customer
        self.product = product
        self.quantity = quantity

    def get_cost(self):
        return self.product.price * self.quantity

picked_products = random.sample(all_products, 10)

with open("products.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "category", "name", "price", "currency"])

    cur = db.conn.cursor()

    for i, (category, name) in enumerate(picked_products, start=1):
        row = (i, category, name, random.randint(10,200), random.choice(currencies))
        cur.execute("INSERT INTO products (id, category, name, price, currency) VALUES (?, ?, ?, ?, ?)", row)

        writer.writerow(row)

    db.conn.commit()

with open("customers.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "name", "city", "segment"])

    cur = db.conn.cursor()

    for i in range(1, 21):
        row = (i, random.choice(names), random.choice(cities), random.choice(segments))
        cur.execute("INSERT INTO customers (id, name, city, segment) VALUES (?, ?, ?, ?)", row)

        writer.writerow(row)

    db.conn.commit()

with open("orders.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "customer_id", "product_id", "quantity", "date"])

    with open("customers.csv", "r", newline="", encoding="utf-8") as csvfile:
        customer_rows = list(csv.DictReader(csvfile))

    with open("products.csv", "r", newline="", encoding="utf-8") as csvfile:
        product_rows = list(csv.DictReader(csvfile))

    cur = db.conn.cursor()
    
    for i in range(1, 201):
        start_date = date(2026, 1, 1)
        order_date = start_date + timedelta(days=random.randint(0, 364))

        customer_id = random.randint(1, len(customer_rows))
        product_id = random.randint(1, len(product_rows))

        row = (i, customer_id, product_id, random.randint(1, 5), order_date.isoformat())
        cur.execute("INSERT INTO orders (id, customer_id, product_id, quantity, date) VALUES (?, ?, ?, ?, ?)", row)
        writer.writerow(row)

    db.conn.commit()

cur = db.conn.cursor()
for table in ["customers", "products", "orders"]:
    count = cur.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
    print(table, count)