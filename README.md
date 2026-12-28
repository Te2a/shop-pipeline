# Shop Data Pipeline

A practice project built around a fictional shop. All data is randomly generated.

## What it does

Generates data and saves it to CSV files and a SQLite database (`shop.db`):

- **products:** 10 products with category, name, price and currency
- **customers:** 20 customers with name, city and segment
- **orders:** 200 orders from 2026, linked to customers and products by foreign keys

## How to run

Needs Python 3. No extra libraries.

```
python main.py
```

Delete `shop.db` before running it again, otherwise the inserts fail on duplicate ids.

## Planned

- SQL analysis (joins, GROUP BY, window functions)
- pandas reports
- NBP exchange rates
- Tests and logging