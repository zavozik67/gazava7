products = {
    "Ноутбук": {"price": 50000, "sold": 15},
    "Мышь": {"price": 1000, "sold": 45},
    "Клавиатура": {"price": 2500, "sold": 30},
    "Монитор": {"price": 30000, "sold": 8}
}

# 1. Самый продаваемый
best_sold = max(products, key=lambda x: products[x]["sold"])
print(f"Самый продаваемый товар: {best_sold}")

# 2. Общая выручка и 3. Лидер по выручке
total_revenue = 0
best_revenue_product = None
max_revenue = 0

for name, data in products.items():
    revenue = data["price"] * data["sold"]
    total_revenue += revenue
    if revenue > max_revenue:
        max_revenue = revenue
        best_revenue_product = name

print(f"Общая выручка: {total_revenue}")
print(f"Наибольшая выручка у: {best_revenue_product} ({max_revenue})")