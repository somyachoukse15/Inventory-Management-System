# inventory management system in which if user press 1 it will add product , 
# if user press2 it will show all the products 
# if user press 3 update stock 
# if press 4 delete product by id 
# search product by name
# search product by category
# view in stock product
# exit applicatiom

def main():
    greet()
    try:
        while True:
        
            option=int(input("Enter your choice : "))
            if option==1:
                view_product_details(inventory)
            elif option==2:
                add_product()
            elif option==3:
                update_stock()
            elif option==4:
                delete_product()
            elif option==5:
                search_product_by_name()
            elif option==6:
                search_product_by_category()
            else:
                print("Program exited successfully")
                exit()
                break
    except:
        print("Invalid input! Program exited")



inventory=[
    {"id": 101, "name": "M3 Pro MacBook", "category": "Electronics", "price": 1999.99, "stock": 12, "rating": 4.8},

    {"id": 102, "name": "MX Master 3S Mouse", "category": "Electronics", "price": 99.99, "stock": 45, "rating": 4.7},

    {"id": 103, "name": "Ergonomic Desk Chair", "category": "Furniture", "price": 349.50, "stock": 8, "rating": 4.3},

    {"id": 104, "name": "34\" UltraWide Monitor", "category":

    "Electronics", "price": 699.00, "stock": 0, "rating": 4.6}, {"id": 105, "name": "Keychron Keyboard", "category": "Electronics",

    "price": 129.99, "stock": 25, "rating": 4.5},
]


def view_product_details(inventory):
    print("="*15,"current store catalog","="*15)
    print (f"id" "\t","     product_name","\t","         category","\t",       "price","\t","stock")
    # print(f"{'id':<6}  {'product_name':<25}  {'category':<15 } { 'price':<12}  {'stock':<8}")

    print("-"* 50)
    for product in inventory:
        print(f"{product['id']:<6}     {product['name']:<25}  {product['category']:<15}  {product['price']:<12}  {product['stock']:<8}")


def add_product():
    product_id=int(input("Enter product id"))
    product_name=input("Enter prodcut name")
    product_category=input("Enter product category")
    product_price=input("Enter product price")
    product_stock=input("Enter product stock")

    product={
        "id":product_id,
        "name":product_name,
        "category":product_category,
        "price":product_price,
        "stock":product_stock,
    }

    inventory.append(product)
    print("Product added successfully")

def update_stock():
    global inventory
    product_id=int(input("Enter id of product of which you want to update stock : "))
    new_stock=input("Enter new stock : ")
    def update_stock_by_id(product):
        if product["id"]==product_id:
            product["stock"]=new_stock
        return product
    inventory = list(map(update_stock_by_id, inventory))

def delete_product():
    global inventory
    product_id=int(input("Enter product id : "))
    inventory=list(filter(lambda product: product["id"]!=product_id, inventory))
    # print(inventory)

def search_product_by_name():
    product_name=input("Enter product name : ")
    result=list(filter(lambda product:product["name"]==product_name , inventory))
    view_product_details(result)
    

def search_product_by_category():
    product_category=input("Enter product category : ")
    result =list(filter(lambda product:product["category"]==product_category , inventory))
    view_product_details(result)



def greet():
    print("INVENTORY MANAGEMENT SYSTEM")
    print("Press 1 to view product details")
    print("Press 2 to add product")
    print("Press 3 to update stock")
    print("Press 4 to delete product")
    print("Press 5 to search product by name")
    print("Press 6 to search product by category")

if __name__=="__main__":
    main()
