# --- Task 1: Store Customer Orders ---
customer_names = ["Alice", "Bob", "Charlie", "David", "Eve"]

# List of tuples: (Name, Product, Price, Category)
orders = [
    ("Alice", "Laptop", 1200, "Electronics"),
    ("Bob", "T-Shirt", 20, "Clothing"),
    ("Charlie", "Blender", 60, "Home Essentials"),
    ("Alice", "Mouse", 25, "Electronics"),
    ("David", "Jeans", 50, "Clothing"),
    ("Eve", "Headphones", 150, "Electronics"),
    ("Bob", "Vacuum", 80, "Home Essentials"),
    ("Charlie", "Socks", 10, "Clothing"),
    ("David", "Phone Case", 15, "Electronics"),
    ("Eve", "Jacket", 75, "Clothing")
]

# --- Task 2: Classify Products by Category ---
unique_categories = {cat for n, p, pr, cat in orders}
print("--- Available Categories ---")
print(unique_categories)
print("-" * 30)

# --- Task 3 & 4: Analyze and Generate Insights ---
customer_spending = {}
category_revenue = {}

for name, product, price, category in orders:
    customer_spending[name] = customer_spending.get(name, 0) + price
    category_revenue[category] = category_revenue.get(category, 0) + price

# Classifying and Printing Summary
print(f"{'Customer':<10} | {'Total Spent':<12} | {'Classification'}")
print("-" * 45)

for name, total in customer_spending.items():
    if total > 100:
        rank = "High-Value Buyer"
    elif 50 <= total <= 100:
        rank = "Moderate Buyer"
    else:
        rank = "Low-Value Buyer"
    print(f"{name:<10} | ${total:<11} | {rank}")

# Top 3 High Spenders
top_spenders = sorted(customer_spending.items(), key=lambda x: x[1], reverse=True)[:3]
print("\n--- Top 3 Spenders ---")
for i, (name, amount) in enumerate(top_spenders, 1):
    print(f"{i}. {name}: ${amount}")

# --- Task 5: Set Operations ---
electronics_set = {n for n, p, pr, c in orders if c == "Electronics"}
clothing_set = {n for n, p, pr, c in orders if c == "Clothing"}
both = electronics_set.intersection(clothing_set)

print("\n--- Cross-Category Insights ---")
print(f"Customers who bought both Electronics and Clothing: {both if both else 'None'}")
print(f"Total Revenue from Electronics: ${category_revenue.get('Electronics', 0)}")