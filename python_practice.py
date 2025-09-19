# 1.
# Ask the user to enter a temperature in Celsius

userinput = input("Hello! Please enter a temperature in Celsius?")
temp = float(userinput)

# Convert Celsius to Fahrenheit using the formula:
# Fahrenheit = (Celsius x 9/5) + 32

fh = (temp * (9/5)) + 32

# Display the result - nice message :)
# Example: 27 Celsius is equal to X Farenheit !

print(f"{temp} Celsius is equal to {fh} Farenheit!")


# 2.
# Ask the user for a number of seconds
seconds_entered = int(input("Hello, please type a number of seconds"))

# Calculate minutes and remaining seconds for the number given
# Hint: use Floor division to calculate minutes
# Hint: use Modulo to calculate remaining seconds
mins = seconds_entered// 60
sec = seconds_entered% 60


# Display the result
# Example display:  125 seconds is 2 minute(s) and 5 second(s)

print(f"{seconds_entered} seconds is {mins} minute(s) and {sec} second(s)!")


# 3.
# Ask the user for an integer number between 1 and 999 (inclusive)
number = input("Please enter an integer number between 1 and 999 (inclusive)!")

# Add up all the digits and display the sum.
# Example: if integer is 423, the sum of the digits is 9  (4+2+3)
# Hint: make use of Floor division and Modulo

digsum = int(number)


# Add the digits together

hundreds = digsum // 100
tens = (digsum//10) % 10
ones = digsum % 10

digit_sum = hundreds + tens + ones
# Display the result
# Example: The sum of the digits for 423 is: 9

print(f"The sum of the digits for {digsum} is: {digit_sum}")

# 4.
# Ask user for a currency amount and display the number of quarters, dimes,
# nickels, and pennies that would total that amount.
# Add comments at appropiate places like the previous three questions.

#Ask user for a currency amount. Multiply that amount by 100 to get "cents"
money = float(input("Hello, please input a dollar amount! (ex. $2.50) "))
cents = int(money * 100)
#Break down the sum into quarters, dimes, nickels, and pennies that would total that amount. Use floor division (//) 
#for each coin amount, then use %= (modulo) remainder to get leftover coin amount to go to next coin

quarters = cents//25
cents %=25

dimes = cents//10
cents %=10

nickels = cents//5
cents %=5

pennies = cents//1
cents%=1

# Display the result
print(f"The coin amounts for {money} are {quarters} quarters, {dimes} dimes, {nickels} nickels and {pennies} pennies!")