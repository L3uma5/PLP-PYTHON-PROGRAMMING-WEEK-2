# Step 1: Create an empty list called my_list
my_list = []

# Step 2: Append elements 10, 20, 30, 40
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
# my_list is now [10, 20, 30, 40]

# Step 3: Insert 15 at the second position (index 1, because indexing starts at 0)
my_list.insert(1, 15)
# my_list becomes [10, 15, 20, 30, 40]

# Step 4: Extend with [50, 60, 70]
my_list.extend([50, 60, 70])
# my_list is now [10, 15, 20, 30, 40, 50, 60, 70]

# Step 5: Remove the last element
my_list.pop()
# my_list becomes [10, 15, 20, 30, 40, 50, 60]

# Step 6: Sort the list in ascending order (though after the operations it might already be sorted, but we do it anyway).
my_list.sort()
# my_list becomes [10, 15, 20, 30, 40, 50, 60]

# Step 7: Find and print the index of 30
index = my_list.index(30)
print("Index of 30:", index)  # Output: Index of 30: 3
