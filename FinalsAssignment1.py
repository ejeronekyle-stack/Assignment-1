# List Operations
print("=== LIST OPERATIONS ===")
my_list = [3, 1, 4, 2]
print("Original List:", my_list)

# Add 1 new item
my_list.append(5)
print("After Adding 5:", my_list)

# Remove 1 item
my_list.remove(1)
print("After Removing 1:", my_list)

# Sort the list
my_list.sort()
print("After Sorting:", my_list)



# Tuple Operations
print("\n=== TUPLE OPERATIONS ===")
my_tuple = (10, 20, 30)
print("Original Tuple:", my_tuple)

# Try modifying one element
try:
    my_tuple[1] = 25  
except TypeError as e:
    print("Error when modifying tuple:", e)

# Explanation
print("Explanation: Tuples are immutable, meaning their elements cannot be changed after creation.")



# Set Operations
print("\n=== SET OPERATIONS ===")
my_set = {1, 2, 3}
print("Original Set:", my_set)

# Add a value
my_set.add(4)
print("After Adding 4:", my_set)

# Remove a value
my_set.remove(2)
print("After Removing 2:", my_set)

# Print updated set
print("Updated Set:", my_set)



# Dictionary Operations
print("\n=== DICTIONARY OPERATIONS ===")
my_dict = {"name": "Jerone", "age": 20}
print("Original Dictionary:", my_dict)

# Add a new key "grade"
my_dict["grade"] = "A"
print("After Adding Grade:", my_dict)

# Update your "age"
my_dict["age"] = 21
print("After Updating Age:", my_dict)

# Print all keys
print("Dictionary Keys:", my_dict.keys())
