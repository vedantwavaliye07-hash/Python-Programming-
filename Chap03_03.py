name = "vedant"
nameshort1 = name[0:3] # start from index 0 all the way till 3 (excluding 3)
nameshort2 = name[-6 :-3] # start from index -6 all the way till -3 (excluding -3)
print(nameshort1)
print(nameshort2)
'''
 if i say [0:3] it means start from index 0 all the way till 3 (excluding 3)
'''
print(name[:4]) # start from index 0 all the way till 4 (excluding 4) # its same as [0:4]
print(name[2:5]) # start from index 2 all the way till 5 (excluding 5) # its same as [2:5]
print(name[0:]) # start from index 0 all the way till end # its same as [0:len(name)]
