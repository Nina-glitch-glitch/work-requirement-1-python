# ======================================
# Work Requirement 1
# Python Practice Assignment
# ======================================

# Exercise 1: Greeting and Age Check

# Ask the user for name and age
def greeting():
    name = input("Enter your name")
    age = int(input("Enter your age"))

   # Check if the user is old enough  
    if age >= 18:
        print(f"Hello {name}, you are old enough.")

    else:
        print(f"Hello {name}, you are not old enough")



# Exercise 2: Number List Processor

def number_list():

# Ask the user for a number
    n = int(input("Enter a number: "))
    numbers = []

 # Create a list from 1 to n
    for i in range (1, n + 1):
        numbers.append(i)

    print(numbers)

# Check if the list is long or short
    if n > 5:
         print("The list is long")
    else:
        print("The list is short")



    #number_list()

# Exersice 3: Sum of User Inputs

#Ask the user for three numbers
def sum_of_inputs():
    a = input("Enter first number: ")
    b = input("Enter second number: ")
    c = input("Enter third number: ")

#Convert strings to float
    num1 = float(a)
    num2 = float(b)
    num3 = float(c)

#Store numbers in a list
    numbers = [num1, num2, num3]

#add the numbers
    total = num1 + num2 + num3

    print("Numbers:", numbers)
    print("Total:", total)

#Check if the total is even or odd
    if total % 2 == 0:
        print("Your sum is even!")
    else:
        print("Your sum is odd!")




# Exercise 4. Fruit Basket

def fruit_basket():
# Create a dictionary with fruits and quantities
    fruits = {
        "apple": 10,
        "banana": 5,
        "orange": 8,
        "watermelon": 4,
        "pear": 12,
        "kiwi": 6,
        "grape": 5
    }

 # Ask the user for a fruit name
    fruit_name = input("Enter a fruit name: ").lower()

 # Check if the fruit is in the dictionary
    if fruit_name in fruits:
        quantity = fruits[fruit_name]
        print(f"We have {quantity} {fruit_name}.")

 # Print each letter in the fruit name
        for letter in fruit_name:
            print(letter)
    else:
        print("We don't have that fruit.")


# Exercise 5: Temperature Converter        


def temperature_converter():

# Ask the user for temperature in Celsius    
    celsius = float(input("Enter temperature in Celsius: "))

# Convert Celsius to Fahrenheit
    fahrenheit = (celsius * 9/5) + 32
    print("Fahrenheit:", fahrenheit)

# Check temperature
    if fahrenheit > 80:
        print("It's hot!")
    elif fahrenheit > 32:
        print("It's not too hot.")
    else:
        print("It's cold!")


# Choose which exercise to run
# Uncomment ONE function call at a time


if __name__ == "__main__":
    temperature_converter()
    # greeting()
    # number_list()
    # sum_of_inputs()
    # fruit_basket()




   







