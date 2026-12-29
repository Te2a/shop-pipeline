import sqlite3

conn = sqlite3.connect("shop.db")
cur = conn.cursor()

for row in cur.execute("""
    SELECT customers.id, customers.name, COUNT(*) AS order_count
    FROM orders
    JOIN customers
    ON customers.id = orders.customer_id
    GROUP BY customers.id
    ORDER BY order_count DESC
"""):
    print(row)

for row in cur.execute("""
    SELECT products.category, SUM(orders.quantity) AS quantity_sold
    FROM orders
    JOIN products
    ON products.id = orders.product_id
    GROUP BY products.category
    ORDER BY quantity_sold DESC
"""):
    print(row)

for row in cur.execute("""
    SELECT products.currency, SUM(products.price * orders.quantity) AS revenue
    FROM orders
    JOIN products
    ON products.id = orders.product_id
    GROUP BY products.currency
"""):
    print(row)

for row in cur.execute("""
    SELECT customer_id, date, quantity, SUM(quantity) OVER (PARTITION BY customer_id ORDER BY date, orders.id) AS running_total
    FROM customers
    LEFT JOIN orders
    ON customers.id = orders.customer_id
"""):
    print(row)

for row in cur.execute("""
    SELECT products.id, products.category, products.name, SUM(orders.quantity),
        RANK() OVER (ORDER BY SUM(orders.quantity) DESC) AS place
    FROM products
    LEFT JOIN orders
    ON orders.product_id = products.id
    GROUP BY products.id
    ORDER BY place ASC
"""):
    print(row)