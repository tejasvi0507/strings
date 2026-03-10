# Function to demonstrate all data types

def demo():

    # String
    name = "Python"
    print("String:", name)

    # List
    numbers = [10, 20, 30, 40]
    print("List:", numbers)

    # Tuple
    fruits = ("apple", "banana", "mango")
    print("Tuple:", fruits)

    # Set
    myset = {1, 2, 3, 3, 4}
    print("Set:", myset)

    # Dictionary
    student = {
        "name": "Rahul",
        "age": 20,
        "course": "BCA"
    }
    print("Dictionary:", student)

    # Loop example
    print("Numbers in list:")
    for i in numbers:
        print(i)

    # Simple calculation function
    a = 5
    b = 3
    sum = a + b
    print("Sum =", sum)


# Calling the function
demo()