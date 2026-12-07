from product_list import products


def add_product():
    product_name= input("Enter the product name: ").strip().lower()
    product_ID=(input("Enter the product Id: ")).strip().upper()
    buying_price=float(input('Enter the buying price: '))
    selling_price=float(input('Enter the selling price: '))
    quantity = int(input('Enter the quantity: '))

    product={
        "name":product_name,
        "id": product_ID,
        "buying_price": buying_price,
        "selling_price":selling_price,
        "quantity":quantity
        }

    products[product_ID]=product
    return product

while True:
    add_product()

    while True:

        choice=int(input("You want to exit or add new product?  Choose (1. yes / 2. no): "))

        if choice ==1:
            print("Adding new product.")
            continue

        elif choice==2:
            print("Existing product management.")
            break

        else:
            print("Enter a valid choice! try again")


        print("product added succefully!")
        print(products)

    if choice== 2:
        break
        