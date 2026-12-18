"""
This is a practice file
In which to learn Python
Here is a multiline comment.
"""
# Here is a single line comment

print('Hello World')

print("This will be concatonated with the next sentence without making a new line.", end=" STOP ")
print("This is the next sentence.")

print(1)
print(1+1)
print(1*3)
print(int(8/2)) # Needs to be converted to an integer or it defaults to a decimal

print("I have been looking for work for", 10000, "years.") # Adds spaces automatically

# Python has to import a module to do random numbers
import random

print(random.randrange(1, 100))

# Multi-line - can be """text""" OR '''text''' 
multiLine1 = """Oh say can you see
By the dawn's early light"""
multiline2 = '''What so proudly we hailed
At the twilight's last gleaming'''
print(multiLine1[3]) # Prints 's'

# No special characters for strings-within-strings as long as they don't match
string1 = "'Hello there!' he said."
string2 = '"Hello there yourself!" she replied.'

# If they do match, use an escape character
string3 = "\"I haven't seen you in a while!\""
string4 = '\'Likewise!\''

# String length
print(len(string1))

# Check for the existance of a substring:
print("Hello" in string2)

# Check for the NON-existance of a substring:
print("Pastry" not in string2)

# If statement
if "Pastry" not in string2:
  print("This is not about baking.")

# Slicing 
print(string2[1:6]) # Prints 'Hello'
# If there is no start index it will start at the beginning of the string
print(string2[:6]) # Prints '"Hello'
# If there is no end index it will go to the end of the string
print(string2[15:]) # Prints 'urself!" she replied.'

# All uppercase
print(string2.upper())

# All lowercase
print(string2.lower())

# Remove whitespace at the BEGINNING and END
string3 = " Someone remove the extra space! "
print(string3.strip())

# Replace part of the string
print(string2.replace("Hello", "Goodbye"))

# Split a string into an array of substrings
string4 = "squash,cucumbers,watermelons,musk melons"
print(string4.split(",")) #using the "," as the separator

# Concatenate strings with the + symbol]
print("These" + " " + "strings" + " " + "will" + " " + "be" + " " + "combined!")

# Text with variables
numOfApples = 1300
newString = f"You have this many apples remaining: {numOfApples}"
print(newString)

cost = 5
newString = f"The apples are ${cost:.2f} dollars per piece"
print(newString)

newString = f"The cost for all the apples combined is ${cost*numOfApples:.2f}"
print(newString)

# Boolean
print(5 > 6) # False
print(5 < 6) # True
print(5 == 6) # False
print(bool(0)) # False

# Test a string for boolean
print(bool("Hello")) # True
print(bool("")) # False
print(bool(" ")) # True (apparently a space counts)

# More empty things that evaluate to False
print(bool(None))
print(bool(()))
print(bool([]))
print(bool({}))

# Functions can return booleans
def returnsTrue() :
  return True

def returnsFalse() :
  return False

print(returnsTrue())
print(returnsFalse())

# // = Floor division - returns just the integer from division (EX: 3.33 would be 3 instead)
print(10//3)

# 'Walrus' opperator
numList = [1, 2, 3, 4, 5, 6, 7]
if (count := len(numList)) > 3:
    print(f"Count has {count} elements")

# Chaining operators
number = 6
print(1 < number < 10)
print(1 < number and number < 10)

# is and is not
# is checks if the object is the EXACT SAME object in memory
# == checks if the object is equivalent to the the other object
print(number is 6) # True
print(number is 16) # False
print(number is not 6) # False
print(number is not 16) # True

# in and not in
print(number in [6, 7, 8]) # True
print(number not in [6, 7, 8]) # False

# in is case sensitive!
print("It" in "It is alive!") # True
print("It" in "it is alive!") # False
print("Zounds" in "It is alive!") # False

# Bitwise Operators
# Sets bit to 1 if both bits are 1, 0 otherwise
print(6 & 3) # Prints 2

# Sets bit to 1 if either bit is 1, 0 otherwise
print(6 | 3) # Prints 7

# Sets bit to 1 if ONLY one bit is 1, 0 otherwise
print(6 ^ 3) # Prints 5

# Operator precedence:
# Parenthesis ()
# Exponent **
# Unary -x, +x, ~x
# Multiplication, division, floor division, and modulus *, /, //, %
# Addition and subtraction +, -
# Bitwise shifts <<, >>
# Bitwise And &
#Bitwise XOR ^
# Bitwise Or |
# Comparisons ==, !=, >, >=, <, <=, is, is not, in, not in
# Logical Not not
# Logical And and
# Logical Or or
# Anything on the same level is left to right


# Lists can have duplicates
newList = [1, 1, 2, 3, 5]

# Lists can have different data types!
manyTypeList = ["Hello", 1, 2, False]

newList2 = list((3,6,9,15))
print(newList2)

# Can use a negative index to start from the end!
print(newList2[-1]) # Prints 15

# Can specify a range of indexes
print(newList2[1:3]) # Prints [6, 9]
print(newList2[-4:-2]) # Prints [3, 6]

# Check for an item in the list:
if 6 in newList2:
  print("Item found.")

# Replace an item in the list
newList2[1] = 9
print(newList2[1])

# Replace multiple items in the list
newList2[1:3] = [-1, 0]
print(newList2)

# Items move if a different number of replacements are given
newList2[1:3] = [11]
print(newList2)
newList2[0:1] = [3, 6, 9, 12, 15, 18]
print(newList2)

# Add an item without changing an existing item
index = 1
newList2.insert(index, 54)
print(newList2)

# Add an item to the end
newList2.append(77)
print(newList2)

# Combine lists
# NOTE: extend() works for any iteratable thing (sets, tuples), not just lists
newList2.extend(newList)
print(newList2)

# Remove an item from the list - only the first occurance!
newList2.remove(1)
print(newList2)

# Remove the item at the end of the list
newList2.pop()
print(newList2)

# Remove an item at a specific index
newList2.pop(0)
print(newList2)

del newList2[2]
print(newList2)

# Empty the list
newList2.clear()
print(newList2)

# Loop through list
for x in newList:
   print(x)

# Or use the length of the list
for x in range(len(newList)):
  print(newList[x])

# Or use list syntax
[print(x) for x in newList]

# Or use a while loop
x = 0
while x < len(newList):
  print(newList[x])
  x = x + 1

# Check for words with a specified letter in them
checkList = ["moschata", "mixta", "maxima", "pepo"]
newList3 = []
for i in checkList:
  if "m" in i:
    newList3.append(i)

print(newList3)

# Or use the short version with some add-ons:
newList4 = [x.upper() for x in checkList if "m" in x] # Note: the 'if' portion is optional
print(newList4)

# Sort the list alphabetically
newList4.sort()
print(newList4)

# Sort numbers from highest to lowest
newList.sort(reverse = True)
print(newList)

# Sort numbers from lowest to highest
newList.sort()
print(newList)

# Sort is case sensitive - capital letters go first
capsList = [ "MIXTA", "moschata", "maxima", "PEPO"]
capsList.sort()
print(capsList) # Prints ['MIXTA', 'PEPO', 'maxima', 'moschata']

# Make all the letters the same case in the sort to make it case insensitive
capsList.sort(key = str.lower)
print(capsList) # Prints ['maxima', 'MIXTA', 'moschata', 'PEPO']

# Copy a list
newCapsList = capsList.copy()
print(newCapsList)

# Alternate way to copy a list
newCapsList2 = list(newCapsList)
print(newCapsList2)

# Alternate way to copy a list
newCapsList3 = newCapsList[:]
print(newCapsList3)

# Tuples - data collection like lists
# Tuples are unchangable. This includes the order of items in the tuple.
newTuple = (1, 2, 3, 4)
print(newTuple)

# Tuples allow duplicates
newTuple2 = (3, 5, 7, 9, 3, 5, 7)
print(newTuple2)

# Tuples can have only one item, but they have to have a comma to tell Python they're a tuple
singleItemTuple = ("one",)
print(singleItemTuple)

# Tuples can be empty
emptyTuple = ()
# Tuples are objects with type 'tuple'
print(type(emptyTuple))

# Tuples can contain any data type
# Tuples can also contain different data types at the same time
diffDataTuple = ("xyz", False, True, 36, "ocean")
print(diffDataTuple)

# Get Tuple length
print(len(diffDataTuple))