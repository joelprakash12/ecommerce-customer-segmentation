from src.data_generation import generate_data
from src.data_cleaning import clean_data
from src.segmentation import segment_customers, region_analysis, category_analysis
from src.analysis import print_dashboard

# Step 1: Generate Data
orders = generate_data()

print("Total Orders Generated:", len(orders))
print("Sample Raw Data:", orders[:2])

print("\nChecking None values in raw data...")
none_count = sum(1 for o in orders if o["amount"] is None)
print("Total None values:", none_count)


# Step 2: Clean Data
clean_orders = clean_data(orders)

print("\nClean Orders Count:", len(clean_orders))
print("Sample Clean Data:", clean_orders[:2])

print("\nChecking data before segmentation...")

# Step 3: Segmentation
segments = segment_customers(clean_orders)
print("\nSegments Data:", segments)

region_groups = region_analysis(clean_orders)
category_groups = category_analysis(clean_orders)

# Step 4: Output
print_dashboard(segments, region_groups, category_groups)

import csv

keys = clean_orders[0].keys()

with open("data/processed/orders.csv", "w", newline='', encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=keys)
    writer.writeheader()
    writer.writerows(clean_orders)

print("✅ Data exported to CSV")
