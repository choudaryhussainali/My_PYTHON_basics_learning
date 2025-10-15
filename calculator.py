def Add(num1,num2):
    sum = num1 + num2
    return sum

def Sub(num1,num2):
    subtraction = num1 - num2
    return subtraction

def Multiply(num1,num2):
    multiply = num1 * num2
    return multiply

def Divide(num1,num2):
    div = num1/num2
    return div

print("Welcome To the Calculator")
print("Select Operation you want to perform :")
print("1. add")
print("2. subtract")
print("3. multiply")
print("4. Divide")

choice = input("Enter the number you want to select : ")

num1 = float(input("Enter 1st number  :"))
num2 = float(input("Enter 2nd Number  :"))

if choice == "1":
    print(f"The sum of {num1} and {num2} is {Add(num1,num2)}")

elif choice == "2":
    print(f"The subtraction of {num1} and {num2} is {Sub(num1,num2)}")

elif choice == "3":
    print(f"The multiplication of {num1} and {num2} is {Multiply(num1,num2)}")

elif choice == "4":
    print(f"The division of {num1} and {num2} is {Divide(num1,num2)}")

else:
    print("Error! Choose a valid Operation")






