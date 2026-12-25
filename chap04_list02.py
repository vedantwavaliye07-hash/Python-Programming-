friends = ["apple","vedant",47,48.3,False,"BMW"]

print(friends) 

friends.append("cherry") # we can add an item to the end of a list using the append() method
print(friends)

l1 = [1,321,5,0,554,8,61,67,4,231,54,9,4163]
l1.sort() # we can sort the items of a list in ascending order using the sort() method
print(l1)

l1.reverse() # we can reverse the order of the items in a list using the reverse() method
print(l1)

l1.insert(2, 1010) # we can insert an item at a specific index in a list using the insert() method
print(l1)

l1.pop(2) # we can remove an item from a list using the pop() method, which removes the item at the specified index
print(l1)
print(l1.pop(2)) # we can also print the item that was removed by the pop() method

value = l1.pop(2) # we can also store the item that was removed by the pop() method in a variable
print(value)
print(l1)

l1.remove(554) # we can remove a specific item from a list using the remove() method
print(l1)
