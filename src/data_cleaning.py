##data cleaning

def clean_data(orders):
    unique_ids = set()
    clean_orders =[]

    for o in orders:
        if o["amount"] is not None: # ✅ check first
           
           if o["order_id"] not in unique_ids:
             
             clean_orders.append(o)
             unique_ids.add(o["order_id"])

    return clean_orders