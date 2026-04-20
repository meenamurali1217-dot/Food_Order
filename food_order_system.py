class Food_menu:
    def __init__(self, id, item, category,price):
        self.id = id
        self.item = item
        self.price = price
        self.category = category
    
menu_list = [
    Food_menu(1, " biryani ", "non-veg  ", 140),
    Food_menu(2, " chicken  ", "non-veg  ", 120),
    Food_menu(3, " paneer   ", "veg      ", 100),
    Food_menu(4, " roti     ", "veg      ", 20),
    Food_menu(5, " soda     ", "drinks   ", 50),
    Food_menu(6, " juice    ", "drinks   ", 60),
    Food_menu(7, " ice-cream", "dessert  ", 80),
    Food_menu(8, " cake     ", "dessert  ", 150),
    Food_menu(9, " salad    ", "appetizer", 70),
    Food_menu(10, "soup     ", "appetizer", 90)
]

class Orders:
    def __init__(self, order_id,qty, name):
        self.qty = qty
        self.order_id=order_id
        self.name=name
        self.total=name.price*qty

orders = []

def display_menu():
    print("\n ________Item List _____")
    for item in menu_list:
        print(f"\nid: {item.id} - {item.item} - {item.category} - Price: {item.price}")


def find_item(id):
    for item in menu_list:
        # print(item.id)
        if item.id==id:
            return item
    return None
    

def add_item():
    order_id = int(input("Enter your food order id :"))
    id=int(input("Enter item id :"))
    item_id=find_item(id)

    if item_id:
        Quantity = int(input("How numch Quantity you want :"))
        order=Orders(order_id, Quantity,item_id)

        orders.append(order)

        print("\nOrder created successfully ")
        print("Total Amount : ",order.total)
    else:
        print("\nItem not found ?")


def remove_item():
    order_id = int(input("Enter your food order id :"))
    item_id = int(input("Enter item id :"))
    for order in orders:
        if order.order_id==order_id and order.name.id==item_id:
            orders.remove(order)
            print("\nOrder removed successfully ")
            return
    print("\nOrder not found ?")


def display_orders():
    print("\n ________Order List _____")
    for order in orders:
        print("\nOrder ID : ",order.order_id,"  - ", "Item Name : ",order.name.item,"  - ","Quantity : ",order.qty,"  - ","Total Amount : ",order.total)
    
def calculate_total():
    total=0
    for order in orders:
        total+=order.total
    return total

def discount(total):
    if total>500:
        return total*0.1
    elif total>300:
        return total*0.05
    else:
        return 0

def bill():
    total=calculate_total()
    print("\nTotal Amount : ",total)
    discount_amount=discount(total)
    print("Discount : ",discount_amount)
    print("Amount to be paid : ",total-discount_amount)

while True:
    print("\n1.Menu card.\n2.Give order.\n3.Remove order.\n4.View orders.\n5.Bill\n6.Exit")
    
    choice=input("Enter choice : ")

    if choice=="1":
        display_menu()
    elif choice=="2":
        add_item()
    elif choice=="3":
        remove_item()
    elif choice=="4":
        display_orders()
    elif choice=="5":
        bill()
    elif choice=="6":
        break
    else:
        print("\nInvalid choice !")