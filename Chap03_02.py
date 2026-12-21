name = "Vedant"
print(len(name)) # len = length of the string

print(name.endswith("ant")) # check if the string ends with "ant"

print(name.startswith("Ved")) # check if the string starts with "Ved"

print(name.capitalize()) # capitalize the first letter of the string

print(name.upper()) # convert the string to uppercase

print(name.lower()) # convert the string to lowercase

A="hello     world"
print(A.find("world")) # find the index of the substring "world" in the string A

B="Vedant is a good good boy"
print(B.replace("good", "bad")) # replace the substring "good" with "bad" in the string B

title = "Python is a programming language"
print(title.split()) # split the string into a list of words

strip = "   Vedant   "
print(strip.strip()) # remove leading and trailing whitespace from the string

join = " ".join(["Vedant", "is", "a", "good", "boy"]) # join the list of words into a single string with spaces
print(join)
