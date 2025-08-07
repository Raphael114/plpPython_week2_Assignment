my_list = []  # Creating an empty list

my_list.append(10)
my_list.append(20)  #Appending values to the list
my_list.append(30)
my_list.append(40)

my_list.insert(1, 15)  # Inserting 15 at the second position (index 1)

my_list.extend([50, 60, 70])  # Extending with another list

my_list.pop()  # Removing the last element

my_list.sort()  # Sorting in ascending order

index_30 = my_list.index(30)  # Finding index of value 30

print("Index of 30:", index_30)
print("Final list:", my_list)  # Printing the final list