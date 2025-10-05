class Item:
    def __init__(self, name: str, price: float, quantity: int, description: str):
        self.item_name: str = name
        self.item_price: float = price
        self.item_quantity: int = quantity
        self.description: str = description


    def print_item(self):
        return str(str(self.item_name) + " " + str(self.item_quantity) + " @ $" + str(self.item_price) + " = $" + str(self.item_price * self.item_quantity))

class ShoppingCart():
    def __init__(self, name: str, date: str):
        self.customer_name = name
        self.current_date = date
        self.cart_items: list = []

    def add_item(self, item: Item):
        self.cart_items.append(item)
        print("Item added successfully!")

    def remove_item(self, name: str):
        item = self.find_item(name)
        if item:
            self.cart_items.remove(item)
            print("Item removed!")
    
    def modify_item(self, name: str, value: str):
        item = self.find_item(name)
        if item:
            item.item_quantity = int(value)
            print("Item quantity changed successfully!")
        
    
    def print_total(self):
        print(self.customer_name + "'s Shopping Cat - " + self.current_date)
        print("Number of Items: " + str(len(self.cart_items)))
        total = 0
        for item in self.cart_items:
            print(item.print_item())
            total += (item.item_price * item.item_quantity)
        print("Total: $" + str(total))

    def print_desc(self):
        print(self.customer_name + "'s Shopping Cat - " + self.current_date)
        print("Item Descriptions")
        for item in self.cart_items:
            print(item.item_name + ": " + item.description)
    
    def find_item(self, name: str):
        item = next((i for i in self.cart_items if i.item_name == name), None)
        if item:
            return(item)
        else:
            print("Item not found in cart.")
            return(None)
        

def print_menu():
    print("MENU")
    print("a - Add item to cart")
    print("r - Remove item from cart")
    print("c - Change item quantity")
    print("i - Output items' descriptions")
    print("o - Output shopping cart")
    print("q - Quit")
    print("Choose an option:")

def main():
    cart = ShoppingCart("TempName", "TempDate")
    cart.customer_name = input("Enter customer's name: ")
    cart.current_date = input("Enter today's date: ")
    print("Customer name: " + str(cart.customer_name))
    print("Today's date: " + str(cart.current_date))

    while True:
        print_menu()
        option = input()
        while True:
            if option == "q":
                print("Closing!")
                exit()
            if option == "a":
                print("ADD ITEM TO CART")
                tempName = input("Enter the item name: ")
                tempDesc = input("Enter the item description: ")
                tempPrice = float(input("Enter the item price: "))
                tempQuan = int(input("Enter the item quantity: "))
                newItem = Item(tempName, tempPrice, tempQuan, tempDesc)
                cart.add_item(newItem)
                break
            if option == "r":
                print("REMOVE ITEM FROM CART")
                remName = input("Enter the name of the item to remove: ")
                cart.remove_item(remName)
                break
            if option == "c":
                print("CHANGE ITEM QUANTITY")
                changeName = input("Enter the name of the item to change: ")
                changeQuan = input("Enter the new quantity: ")
                cart.modify_item(changeName, changeQuan)
                break
            if option == "i":
                cart.print_desc()
                break
            if option == "o":
                cart.print_total()
                break

if __name__ == "__main__":
    main()