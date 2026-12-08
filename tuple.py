# create a tuple and print all elementss

"""t = (10,20,30,40,50)

print(t)"""

# access the first and last element of a tuple

"""t = (10,20,30,40,50)

print("first:", t[0])
print("last:",t[-1])"""

# find the length of a tuple

"""t = (10,20,30,40,50)

print("length:",len(t))"""

# find the maximum and minimum values
"""t = (15,25,5,40,10)

print("maximum:",max(t))
print("minimum:",min(t))"""

# calculate the sum of tuple element
"""t = (10,20,30,40)

print("sum:",sum(t))"""

# count even and odd numbers
"""t = (10,15,20,25,30,35)

even = 0
odd = 0

for i in t :
    if i % 2 == 0:
        even += 1
    else: 
        odd += 1

print("even:",even)
print("odd:",odd) """

# checks whether an element exists in a tuple
"""t = (10,20,30,40,50)

num = 30

if num in t:
    print("element found")
else:
    print("element not found") """

# count the occurence of an element
"""t = (10,20,10,30,10,40)

print("count:", t.count(10))"""

# find the indexx of an element
"""t =(10,20,30,40,50)

print("index:",t.index(30))"""

# reverse a tuple
"""t = (10,20,30,40,50)

rev = t[::-1]

print(rev)"""

# print tuple elements using a for loop
"""t = (10,20,30,40,50)

for i in t:
    print(i)"""

# print only even numbers from a tuple
"""t = (10,15,20,25,30,35)

for i in t:
    if i %2 == 0:
        print(i)"""

# print only odd numberss from a tuple.
"""t = (10,15,20,25,30,35)

for i in t:
    if i % 2 != 0:
        print(i)"""

# find the second largest number
"""t = (10,50,30,40,20)

new_t = tuple(set(t))
sorted_t = sorted(new_t)

print("second largest:", sorted_t[-2])"""

# concatenate two tuple
"""t1 = (10,20,30)
t2 = (40,50,60)

t3 = t1 + t2
print(t3)"""

# repeat a tuple three times
"""t =(10,20,30)

print( t * 3)"""

# convert list into a tuple
"""lst = [10,20,30,40]

t = tuple(lst)
print(t)"""

# separate postive and negative numbers
t = (10,-5,20,-15,30,-25)

positive = ()
negative = ()

for i in t:
    if i > 0:
        positive += (i,)
    elif i < 0:
        negative += (i,) 

print("positive:",positive)
print("negative:",negative)           