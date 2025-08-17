# creating an empty list
my_list = []

# Adding elements to the list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print(my_list)

# Inserting an element at a specific position
my_list.insert(1,15)
print(my_list)

# Extending the list with another list
new_list = [50,60,70]
my_list.extend(new_list)
print(my_list)

# Removing an element from the list
my_list.pop(4)
print(my_list)

# Sorting the list
my_list.sort()
print(my_list)

# Find the index of the value 30 in my_list
index_30 = my_list.index(30)
print(f"The index of 30 in my_list is: {index_30}")

