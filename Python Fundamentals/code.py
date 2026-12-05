##############################################################################################################################
# Lecutre 1
##############################################################################################################################

print("Hello World")

# print -> this is a function

# Each print is a new line
print("Hello World")
print("next line")

# if we want to insert in a single line we can use , parameter
print("Hello World", "Same line")

# if we want to insert 2 lines in single print use \n
print("Hello World\nnext line") 

# all ASCII and Unicodes are part of data and literals in python

##############################################################################################################################
# Lecture 2- Variables and Data Types
##############################################################################################################################

# IDENTIFIERS: 
# 1. These are the names given to variables, functions, classes, etc. in Python. (kisi bhi cheez ka naam))
# 2. These Identifiers are case sensitive, meaning that uppercase and lowercase letters are treated as distinct.
# 3. Identifiers must start with a letter (a-z, A-Z) or an underscore (_), followed by letters, digits (0-9), or underscores.


name = "Pranav" # string    
age = 20 # integer
PI = 3.14 # float

print(name, age, PI)
print(type(name), type(age), type(PI)) # type() function is used to check the data type of variable
# output of the above line: <class 'str'> <class 'int'> <class 'float'>

