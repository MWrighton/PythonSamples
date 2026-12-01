# Data types in Python
# Each of these has their own constructor
# String
# Strings are arrays
# There is NOT a char type, it's just a string with one character in it
a = "Hello" # str
# Number types in Python: int, float, complex
b = 1 # int
c = 2.0 # float - can also use e, EX: 6e4
d = 1j # complex - the 'j' is equivalent to the imaginary 'i' but is a j because of reasons outside the scope of this exercise

e = ["turkey", "mashed potatoes", "gravy"] # list
f = ("turkey", "mashed potatoes", "gravy") # tuple
g = range(6) # range of numbers between 0 and the number listed
h = {"day" : 1, "era" : "Year of Our Lord"} # dict - for key-value pairs
i = {"maxima", "moschata", "pepo", "mixta"} # set
j = frozenset({"maxima", "moschata", "pepo", "mixta"}) # frozenset - an immutable, hashable set
k = True # boolean
l = b"Cucurbita" # byte
m = bytearray(4) # bytearray
n = memoryview(bytes(5)) # Memoryview - provides direct access to an object's memory without copying it
o = None # Nonetype - indicates no value, similar to null