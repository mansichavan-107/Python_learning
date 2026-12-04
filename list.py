
# 1) create a list and print all elemets

"""numbers = [10,20,30,40,50]

print(numbers)"""

# 2) find the length of a list

"""numbers = [10,20,30,40,50]

print(len(numbers))"""

# 3) find the largest number without using max()

"""numbers = [10,20,30,40,50]

largest = numbers[0]

for i in numbers:
    if i > largest:
        largest = i

print("largest:",largest)"""

# 4) find the smallest number without using min()

"""numbers = [10,50,20,80,30]

smallest = numbers[0]

for i in numbers:
    if i < smallest:
        smallest = i

print("smallest:",smallest)"""

# 5) find the sum of all elements

"""numbers = [10,20,30,40]

total = 0

for i in numbers:
    total += i

print("sum:",total)"""

# 6) count even and odd numbers.

"""numbers = [10,15,20,25,30,35]

even = 0
odd = 0

for i in numbers:
    if i % 2 == 0:
        even += 1
    else :
        odd += 1

print("even:",even)
print("odd:",odd)  """


# 7) print only even numbers
"""numbers = [1,2,3,4,5,6,7,8]

for i in numbers:
    if i % 2 == 0:
        print(i)"""


# 8) print only odd numbers
"""numbers = [1,2,3,4,5,6,7,8]

for i in numbers:
    if i % 2 !=0:
        print(i)"""

# 9) reverse a list without using reverse().
"""numbers = [10,20,30,40,50]

reverse_list = []
for i in numbers:
    reverse_list.insert(0,i)

print(reverse_list) """

# 10) remove duplicate elements from a list.
"""numbers = [10,20,10,30,20,40]

new_list = []

for i in numbers:
    if i not in new_list:
        new_list.append(i)

print(new_list)"""

# 11) search an element in a list.
"""numbers = [10,20,30,40,50]

search = 30

if search in numbers:
    print("element found")
else :
    print("element not found")"""

# 12) count positive and negative numbers.
"""numbers = [10,-20,30,-40,50,-5]

positive = 0
negative = 0

for i in numbers:
    if i > 0:
        positive += 1
    elif i < 0:
        negative += 1

print("positive:",positive)
print("negative:",negative)"""

# 13) find the second largest number.
"""numbers = [10,50,20,40,80]

unique = list(set(numbers))
unique.sort()

print("second largest:",unique[-2])"""

# 14) separate prime numbers from a list.
"""numbers = [2,3,4,5,6,7,8,9,11]

for num in numbers:
    if num > 1:
        count = 0

        for i in range(2,num):
            if num % i == 0:
                count += 1

        if count == 0:
            print(num) """

# 15) find the frequency of each element.
"""numbers = [10,20,10,30,20,10]

for i in numbers:
    if numbers.index(i) == numbers.index(i):
        count = numbers.count(i)

        print(i,"=",count)"""

# 16) merge two lists.
"""list1 = [10,20,30]
list2 = [40,50,60]

result = list1 + list2

print(result)"""

# 17) find common elements between two lists.
"""list1 = [10,20,30,40]
list2 = [30,40,50,60]

for i in list1:
    if i in list2:
        print(i)"""

# 18) find the average of list elements
"""numbers = [10,20,30,40,50]

total = 0

for i in numbers:
    total += i

average = total / len(numbers)
print("average:",average)"""

# 19) sort a list without  using sort().
"""numbers = [50,20,40,10,30]

for i in range(len(numbers)):
    for j in range(i + 1,len(numbers)):
        if numbers[i] > numbers[j]:
            numbers[i],numbers[j] = numbers[j],numbers[i]

print(numbers)"""

# 20) find the sum of even and odd numbers seprately
numbers = [10,15,20,25,30,35]

even_sum = 0
odd_sum = 0

for i in numbers:
    if i % 2 == 0:
        even_sum += i
    else:
        odd_sum += i

print("even sum:",even_sum) 
print("odd sum:",odd_sum)          
    



