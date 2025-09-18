"""" List comprehension = a concise way to create lists in python. 
Compact and easier way to read then traditional loops [expression for singular value in iterable it condition] """





#traditional loop

doubles = [] #empty list or array

for x in range(1, 11):  # second argument is exclusive
    doubles.append(x * 2)

print(doubles)

# loop rewritten as list comprehension
doubles = [x * 2 for x in range(1, 11)]
print(doubles)