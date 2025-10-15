# Creating a list
fruits = ["apple", "banana", "cherry", "orange"]

# Printing the list
print("Fruits list:", fruits)

# Accessing elements by index
print("First fruit:", fruits[0])  # Accessing the first element
print("Last fruit:", fruits[-1])  # Accessing the last element

# Slicing the list (get a part of the list)
print("First two fruits:", fruits[:2])  # Elements from the start up to index 2
print("Fruits from index 1 onwards:", fruits[1:])  # Elements from index 1 to the end

# Adding elements to the list
fruits.append("grapes")  # Adds to the end of the list
print("After adding grapes:", fruits)

fruits.insert(1, "kiwi")  # Insert "kiwi" at index 1
print("After inserting kiwi:", fruits)

# Removing elements from the list
fruits.remove("banana")  # Removes the first occurrence of "banana"
print("After removing banana:", fruits)

removed_fruit = fruits.pop(2)  # Removes the element at index 2 and returns it
print("After popping the third fruit:", fruits)
print("Removed fruit:", removed_fruit)

# Length of the list
print("Number of fruits:", len(fruits))

# Checking if an element is in the list
print("Is 'apple' in the list?", "apple" in fruits)

# Sorting the list
fruits.sort()  # Sorts the list in alphabetical order
print("Sorted fruits:", fruits)

# Reversing the list
fruits.reverse()  # Reverses the list
print("Reversed fruits:", fruits)

# Combining lists
vegetables = ["carrot", "potato", "tomato"]
all_foods = fruits + vegetables  # Concatenate two lists
print("All foods:", all_foods)

# Nested lists
nested_list = ["apple", [1, 2, 3], "banana"]
print("Nested list:", nested_list)

# Accessing elements in a nested list
print("Second element of the nested list:", nested_list[1][1])  # Access 2 from the nested list
