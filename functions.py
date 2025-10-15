#  ---PARAMETERIZED fUNCTION---

#---> Define a function to calculate the area of a rectangle

def calculate_area(length, width):

    # Multiply length by width to get the area
    area = length * width

    # Print the calculated area
    print("The area of the rectangle is:", area)
    # Return the area value in case we want to use it later
    return area

# Call the function with specific values
result = calculate_area(5, 3)  # Pass 5 as length and 3 as width

# Print the result returned by the function
print("Returned area value:", result)




#   ---Non_PARAMETERIZED FUNCTION---

# Define a function to greet a user
def greet(name):
    print("Hello, " + name + "! Welcome!")

# Call the function
greet("Alice")


def sum(a, b):
    sum = a+b
    return sum

sum = sum(4,5)
print(sum)