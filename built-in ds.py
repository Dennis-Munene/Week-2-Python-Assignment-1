# Step 1: Create an empty list called my_list
my_list = []

# Step 2: Append elements 10, 20, 30, 40 to my_list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
# After Step 2: my_list = [10, 20, 30, 40]

# Step 3: Insert value 15 at the second position (index 1)
my_list.insert(1, 15)
# After Step 3: my_list = [10, 15, 20, 30, 40]

# Step 4: Extend my_list with [50, 60, 70]
my_list.extend([50, 60, 70])
# After Step 4: my_list = [10, 15, 20, 30, 40, 50, 60, 70]

# Step 5: Remove the last element
my_list.pop()  # Removes the last item (70)
# After Step 5: my_list = [10, 15, 20, 30, 40, 50, 60]

# Step 6: Sort the list in ascending order
my_list.sort()
# After Step 6: my_list = [10, 15, 20, 30, 40, 50, 60]

# Step 7: Find and print the index of the value 30
index_of_30 = my_list.index(30)
print("Index of 30:", index_of_30)  # Output: Index of 30: 3