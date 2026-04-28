from faker import Faker
import random

def generate_data():
    fake = Faker("fr_FR")
    
    #Define the regions of France which cover all regions of the country(North, South, East West) 
    #Define categories of products that are commonly sold in France
    regions =["Île-de-France", "Provence-Alpes-Côte d'Azur", "Nouvelle-Aquitaine", "Auvergne-Rhône-Alpes"]
    categories =["Elecronics", "Clothing", "Grocery"]

    orders =[]

    for i in range(20):
        if random.random() < 0.1:
            amount = None
        else:
            amount = random.randint(100, 3000)
        order =  {
            "order_id" : random.randint(1000, 9999),
            "customer_name" : fake.name(),
            "customer_address" : fake.address(),
            "region" : random.choice(regions),
            "category" : random.choice(categories),
            "amount": amount
        }

        orders.append(order)

     #duplicate the data to create a larger dataset

    orders.append(orders[2])
    orders.append(orders[5])

    print(orders[:5])  # preview
    return orders
# 🔥 CALL THE FUNCTION
generate_data()
