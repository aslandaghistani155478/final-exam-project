def main():
    products = [
        {"name": "toyota car", "price": 5000},
        {"name": "honda car", "price": 6000},
        {"name": "bmw car", "price": 12000},
        {"name": "dodge car", "price": 9000},
        {"name": "ford car", "price": 7500}
    ]
    
    print("Please select the car number:")
    for i, product in enumerate(products, 1):
        print(f"{i}- {product['name']}")
    
    try:
        choice = int(input("please enter the car number:"))
        
        if 1 <= choice <= len(products):
            selected_product = products[choice - 1]
            price = selected_product['price']
            
            tax = price * 0.15
            total_price = price + tax
            
            print(f"total price with tax: {total_price}")
            
        else:
            print("wrong number")
            
    except ValueError:
        print("the number must be integer")

if __name__ == "__main__":
    main()