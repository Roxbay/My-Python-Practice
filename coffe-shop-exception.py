def main():
    print("****** Welcome to The Coffe Shop ****** \n")
    coffee_quantity = quantity("Insert the amount of the coffee: ")
    customer_money = price("Insert the amount of your money: $", coffee_quantity)
    receipt("====== Your Receipt ====== \n", customer_money, coffee_quantity)

# The Function to get the quantity of coffee from the customer    
def quantity(quantity_message):
    while True:
        try:
            quantity_value = int(input(quantity_message))
            
            if quantity_value < 1:
                print("The input is invalid! \n")

            else:
                return quantity_value

        except ValueError:
            print("Please insert a number! \n")

# The Function to get the Customer Money and some calculation
def price(price_message, price_amount):
    while True:
        try:
            price_money = int(input(price_message))
            
            if price_money < 1:
                print("The input is invalid! \n")

            elif price_money < price_amount * 5:
                print("Your Money isn't enough! \n")

            else:
                print("")
                return price_money

        except ValueError:
            print("Please insert a number! \n")

# The Function to print the recipe with some calculation
def receipt(receipt_message, receipt_money, receipt_coffee_quantity):
    print(receipt_message)
    print("Coffee Ordered:", receipt_coffee_quantity, "Coffee")
    print("Amount of the payment: $", receipt_money, sep = "")
    print("Amount of the change: $", receipt_money - receipt_coffee_quantity * 5, sep = "")
    
main()
