products = [
    {"name": "Eco Water Bottle", "tags": ["eco-friendly", "durable", "recyclable"]},
    {"name": "Trail Backpack", "tags": ["durable", "water-resistant", "lightweight"]},
    {"name": "Vegan Leather Wallet", "tags": ["vegan", "stylish", "compact"]},
    {"name": "Bamboo Toothbrush", "tags": ["eco-friendly", "vegan", "biodegradable"]},
    {"name": "Smartwatch", "tags": ["tech", "durable", "stylish"]},
]

while True:
    name = input("Input a preference: ")

    # Add product as dictionary
    products.append(name)

    choice = input("Do you want to add another preference? (y/n): ")
    if choice.casefold() == 'n':
        break

# Display all products
    for element in products:
        print(element)

        
       