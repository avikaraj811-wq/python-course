def greet_customer():
    print("Welcome to the lemonade stand")
    print("Fresh lemonade, made just for you!")
greet_customer()
price_per_cup = float(input("Enter the price for your cup : "))
cups_sold = int(input("Enter the number of cups sold : "))
def calculate_total(price, cups):
    total = price * cups 
    return total
total_cost = calculate_total(price_per_cup, cups_sold)
rounded_total = round(total_cost, 2)
print(rounded_total)
Amount_paid = float(input("Enter amount payed : "))
def calculate_change(paid, total):
    change = paid - total
    return change
change_due = calculate_change(Amount_paid, total_cost)
rounded_change = round(change_due, 2)
def thankyou_message(cups):
    if cups >= 5:
        return"Thanks for the big order"
    else:
        return "thank you"
closing_message = thankyou_message(cups_sold)
print("Lemonade stand receipt")
print("Price per cup : ", price_per_cup)
print("Cups sold : ", cups_sold)
print("Total cost : ", rounded_total)
print("Amount paid : ", Amount_paid)
print(" Change due : ", rounded_change)
print(closing_message)