a = [1, 2, 3, 4, 5]
print(type(a)) # we can check the type of a variable using the type() function

a = (1, 2, 3, 4, 5)
print(type(a)) # we can check the type of a variable using the type() function

a = (1)
print(type(a)) # we can check the type of a variable using the type() function 
               # Note: This is not a tuple, but an integer. To create a tuple with a single item, we need to add a comma after the item. 

a = () 
print(type(a)) # we can check the type of a variable using the type() function

a = (1,2.36, "vedant", True)
print(a) # we can create a tuple with multiple items of different data types
# a[0] = 26 # This will raise an error because tuples are immutable
