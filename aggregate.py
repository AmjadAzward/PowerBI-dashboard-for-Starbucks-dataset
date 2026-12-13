import csv, json
from pathlib import Path
from collections import defaultdict
from datetime import datetime
from decimal import Decimal

folder = Path("Starbucks - Power BI/Dataset/Starbucks")
def rows(name):
    with (folder / (name + "_Table.csv")).open(encoding="utf-8-sig") as f:
        yield from csv.DictReader(f)

products = {p['product_id']: p for p in reversed(list(rows('Products')))}
groups = defaultdict(lambda: [0, 0])
for order in rows('Orders'):
    product = products[order['product_id']]
    date = datetime.strptime(order['transaction_date'], '%d-%m-%Y')
    key = (order['store_location'], date.month, int(order['transaction_time'][:2]),
           date.weekday(), product['product_category'])
    qty = int(order['transaction_qty'])
    groups[key][0] += qty
    groups[key][1] += round(Decimal(product['unit_price']) * 100 * qty)
Path('public/data.json').write_text(json.dumps([k + tuple(v) for k,v in groups.items()], separators=(',',':')))
