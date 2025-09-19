#1. Write a program that asks the user to enter a number representing a distance in kilometers. 
dist = input("Hello, please enter a number representing a distance in kilometers!: ")
#   The program should then convert that distance to miles using the conversion formula:
#       Miles = Kilometers Ã— 0.621371

kms = int(dist)
miles = kms * 0.621371

#Finally, display a message showing both the original distance in kilometers and the converted distance in miles. 
#   For example, if the user enters 10, the program should output:
#   "10 kilometers is equal to 6.21371 miles."

print(f"{dist} kilometers is equal to {miles} miles!")



#2. Write a program that asks the user to enter the length and width of a rectangle. 
print("Hello, we are going to calculate the area of a rectangle.")
length = input("Please enter a number representing the rectangle's length!: ")
width = input("Now please enter a number representing the rectangle's width: ")

# The program should then calculate the area using the formula:
#       Area = Length Ã— Width

len = int(length)
wid = int(width)
area = len * wid

#Finally, display a message showing the dimensions and the calculated area. For example, if the user 
#   enters 5 for length and 3 for width, the program should output:
#   "A rectangle with length 5 and width 3 has an area of 15."

print(f"A rectangle with length {length} and width {width} has an area of {area}!")


#3. Write a program that asks the user to enter an amount in Canadian dollars (CAD). 
amount = input("Hello, please enter an amount of money in Canadian dollars (CAD): ")
#The program should then convert that amount to US dollars (USD) using a fixed exchange rate of 
#   1 CAD = 0.75 USD. 
cad = float(amount)
usd = cad * 0.75
# Finally, display a message showing both the original amount and the converted amount.
#   Example: If the user enters 100, the program should output:
#   "100 Canadian dollars is equal to 75.0 US dollars."
print(f"{cad:.2f} Canadian dollars is equal to {usd:.2f} US dollars")
