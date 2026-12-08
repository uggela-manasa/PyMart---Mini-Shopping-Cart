"""
pymart
-show products
-add to card with quality 
-remove from cart with quality if he want 
-view card
-checkout
-exit
"""
products = {
    101: {"name": "tomato", "quantity": 1, "cost": 30},
    102: {"name": "potato", "quantity": 1, "cost": 25},
    103: {"name": "onion", "quantity": 1, "cost": 40},
    104: {"name": "carrot", "quantity": 1, "cost": 50},
    105: {"name": "cabbage", "quantity": 1, "cost": 35}
}

cart={}
def show_product():
    print('------ available products------')
    for pid,detail in products.items():
        print(f'id--{pid} ,details of name --- {detail["name"]},details of cost--- {detail["cost"]}')
def view_cart():
    print("------ yours cart -------")
    if not cart:
        print("cart is empyt")
    else:
        total=0
        for pid,item in cart.items():
            name=item["name"]
            price=item["price"]
            qty=item["quantity"]
            sub_total=qty*price
            total=total+sub_total
            print(f'{name} (x{qty})-{sub_total}')
        print(f'total:{total}/-')
def add_to_cart():
    show_product()

    try:
        pid=int(input("enter prouduct id to add"))
        if pid in products:
            qty=int(input("enter quantity:"))
            if pid in cart:
                cart[pid]["quantity"]+=qty
            else:
                cart[pid]={
                    'name':products[pid]['name'],
                    'price':products[pid]['price'],
                    'quantity':qty
                }
                print(f'{qty} x {products[pid]['name']} added into cart')
        else:
            print("invalid product id!")
    except ValueError:
        print('invalid input')
def  remove_cart():
    view_cart()
    if not cart:
        return
    try:
        pid=int(input("enter prouduct id to remove"))
        if pid in cart:
            qty=int(input("enter quantity:"))
            current_qty=cart[pid]['quantity']
            if qty==current_qty:
                del cart[pid]
                print('item is deleted from cart')
            elif qty <current_qty:
                cart[pid]['quantity']-=qty
                print('cart updated successfullu')
            else:
                print("you only have{current_qty}")
        else:
            print("item not here")
    except ValueError:
            print('invalid input')
def checkout():
    view_cart()
    if cart:
        confim=input('proceed to checkout(y/n)')
        if confim=='y':
            print('Thank you for shopping at pymart')
        else:
            print('checkout cancelled')

def menu():
    while True:
        print("\n----- PyMart - Mini Shopping Cart -----")
        print("101. View Products")
        print("102. Add to Cart")
        print("103. Remove from Cart")
        print("104. View Cart")
        print("105. Checkout")
        print("106. Exit")
        choice=input("enter coice:")
        if choice=='101':
            show_product()
        elif choice=='102':
            add_to_cart()
        elif  choice=='103':
            remove_cart()
        elif choice=='104':
            view_cart()
        elif choice=='105':
            checkout()
        elif choice=="106":
            print("exiting the pymart.goodbye!")
            break
        else:
            print("invalid choice! please try again.")
menu()