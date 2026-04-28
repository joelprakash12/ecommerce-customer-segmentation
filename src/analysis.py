##Analysis

def metrics(data):
    if len(data) > 0:
        return len(data), sum(data), round(sum(data)/len(data), 2)
    return 0, 0, 0

def print_dashboard(segments, region_groups, category_groups):
    print("📊 MAISONMARCHÉ ANALYSIS (EUR €)\n")
    
    print("🔹 Customer Segments")
    for k in segments:
        print(f"{k}: Count={len(segments[k])}, Total €={sum(segments[k])}")

    print("\n🔹 Region Performance")
    for r in region_groups:
        print(f"{r}: {metrics(region_groups[r])}")

    print("\n🔹 Category Performance")
    for c in category_groups:
        print(f"{c}: {metrics(category_groups[c])}")