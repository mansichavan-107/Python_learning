"""numbers = frozenset([10,20,30,40,50])

print(numbers)
print(type(numbers))"""

#  duplicate values example
"""numbers = frozenset([10,20,20,30,40])

print(numbers)"""

# frozenset using string
"""fruits = frozenset(["apple","mango","banana"])
print(fruits)"""

# frozenset opeartions

"""a = frozenset([10,20,30])
b = frozenset([30,40,50])

print(a.union(b))
print(a.intersection(b))
print(a.difference(b))"""

# frozenset does not allow modification
"""numbers = frozenset([10,20,30])

numbers.add(40)
print(numbers)"""

# create a frozenset
"""a = ([10,20,30,40])
print(a)"""

# find the type of frozenset
"""a = frozenset([1,2,3])
print(type(a))"""

# remove duplicate value
"""a = frozenset([10,20,20,30,30,40])
print(a)"""

# create  a frozenset using a string
"""a = frozenset(["apple","banana","mango"])
print(a)"""

# find the length of frozenset
"""a = frozenset([10,20,30,40,50])
print(len(a))"""

# check whether an element exists
"""a = frozenset([10,20,30,40])

print(20 in a)
print(50 in a)
"""
# find the maximum value
"""a = frozenset([10,50,30,80,20])
print(max(a))"""

# find the minimum value
"""a = frozenset([10,50,30,80,20])
print(min(a))"""

# calculate the sum
"""a = frozenset([10,20,30,40])
print(sum(a))"""

# convert a list into frozenset
"""numbers = [1,2,3,4,5]
a = frozenset(numbers)

print(a)"""

# perform union operation
"""a = frozenset([10,20,30])
b = frozenset([30,40,50])

print(a.union(b))"""

# perform intersection operation
"""a = frozenset([10,20,30])
b = frozenset([20,30,40])

print(a.intersection(b))"""

# perform difference operation
"""a = frozenset([10,20,30,40])
b = frozenset([30,40,50])

print(a.difference(b))"""

# perform symmetric difference
"""a = frozenset([10,20,30])
b = frozenset([30,40,50])

print(a.symmetric_difference(b))"""

# check subset
"""a = frozenset([10,20,30])
b = frozenset([30,40,50])

print(a.issubset(b))"""

# check superset

"""a = frozenset([10,20])
b = frozenset([10,20,30,40])

print(a.issuperset(b))"""

# check disjoint sets
"""a = frozenset([10,20,30])
b = frozenset([40,50,60])

print(a.isdisjoint(b))
"""

# use frozenset in a dictionary
"""a = frozenset([1,2,3])

my_dict = {a : "python"}
print(my_dict[a])"""

# create a frozenset from a tuple
"""numbers = (10,20,30,40)

a = frozenset(numbers)
print(a)"""

# compare two frozenset
a = frozenset([10,20,30])
b = frozenset([30,20,10])

print(a == b)
print(a != b)