# mylist=[] # create a empty list
# print(mylist)
# # Create a list of strings.
# string_list = ["Hello", "Python", "World"]
# print(string_list)
# # Create a list of numbers.
# number_list = [3, 4, 5, 6, 8, 10]
# print(number_list)
# # Create a list of boolean values.
# boolean_list = [True, False, False, True]
# print(boolean_list)
# # Create a mixed list or list with heterogeneous data
# mixed_list = [3, 4, "Python", True]
# print(mixed_list)

# names=["Jeff", "Bill", "Steve", "Mohan"]
# print(names[0]) # returns "Jeff"
# print(names[1]) # returns "Bill"
# print(names[2]) # returns "Steve"
# print(names[3]) # returns "Mohan"
# # print(names[4]) # IndexError: list index out of range

# Create a string.
my_string = "Hello World"
# Create a list of characters from my_string.
character_list = list(my_string)
# Create a list of substrings from my_string.
substring_list = my_string.split()
# Print the results.
print(my_string)        # Output: "Hello World"
print(character_list)   # Output: ['H', 'e', 'l', 'l', 'o', ' ', 'W', 'o', 'r', 'l', 'd']
print(substring_list)   # Output: ['Hello', 'World']


# Create a list.
my_list = [1, 2, 3, 4, 5]
print("before:",my_list)
# Modify an element in the list.
# Note that the first element in
# a list is at index 0.
my_list[2] = 7
# Print the result.
print("after:", my_list)  # output: [1, 2, 7, 4, 5]

my_list = [1, "Hello Python", 7.98]
# Output: 'Hello Python'
print("before: ", my_list[1])

# Output: 'Hello JavaScript'
my_list[1] = "Hello JavaScript"
print("after: ", my_list[1])
print(type(my_list))