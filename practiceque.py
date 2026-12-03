# 1) prime number
# writw a program to check wheter a given number is prime or not
"""num = int(input("enter a number:"))
if num <= 1:
    print("not a prime number")
else:
    for i in range(2,num):
        if num % i == 0:
            print("not a prime number")
            break
    else:
        print("prime number")"""

# 2) largest of three number
# accept three numbers and find the largest without using maax().
"""a = int(input("enter first number:"))
b = int(input("enter second number:"))
c = int(input("enter third number:"))

if a >=b and a >= c:
    print("largest:",a)

elif b >= a and b >= c:
    print("largest:",b) 
else:
    print("largest:",c) """

# 3) palidrome number
# check whether a number is a palidrome without converting it into a string
"""num = int(input("enter a number:"))
temp = num
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

if temp == reverse:
    print("palindrome number")
else :
    print("not a palindrome")"""

# 4) armstrong number
# check whether a number is an armstrong number
"""num = int(input("enter a number:"))
temp = num
total = 0
power = len(str(num))

while num > 0:
    digit = num % 10
    total = total + digit ** power
    num = num // 10

if temp == total:
    print("armstrong number")
else:
    print("not an armstrong number")"""

# 5) fibonacci series
#  print the fibonacci series up to n terms.
"""n = int(input("enter a number:"))

a=0
b=1

for i in range(n):
    print(a,end="")
    a,b=b,a+b"""

# 6) find largest element
# find the largest element from a list without using max().
"""numbers = [10,45,20,56,89]

largest = numbers[0]

for i in numbers:
    if i > largest:
        largest = i

print("largest element:",largest)  """

# 7) find second largest
# find the second - largest element without using sort().
"""numbers = [10,45,89,23,41]
largest = float('-inf')
second = float('-inf')
for i in numbers:
    if i >  largest:
        second = largest
        largest = i

    elif i < largest and i > second:
        second = i

print("second largest:",second)"""

# 8) remove duplicate 
# remove duplicate elements without using set()
"""numbers = [10,20,30,40,10,20] 
new_list = []
for i in numbers:
    if i not in new_list:
        new_list.append(i)
print(new_list) """

# 9) seprate even or odd
# create two seprates lists containing even and odd numbers
"""numbers = [10,15,20,25,30,35]

even = []
odd = []

for i in numbers:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("even numbers:",even)
print("odd numbers:",odd) """

# 10) find missing number
# find the missing number from a list containing numbers from 1 to N.
"""numbers = [1,2,3,5,6]
n = 6

total = n * (n + 1)// 2

missing = total - sum(numbers)

print("missing number:",missing)"""

# 11) find largest and smallest
# find the largest and smallest elements from a tuple without using max() and min()
"""numbers = (45,12,78,35,88,4)

largest = numbers[0]
smallest = numbers[0]

for i in numbers:

    if i > largest:
        largest = i

    if i < smallest:
        smallest = i

print("largest:",largest)
print("smallest:",smallest) """

# 12) count element occurrences
# count how many times a particular element appears in a tuple without using count()
"""numbers = (10,20,30,10,20,30)

search = int(input("enter search element:"))

count = 0

for i in numbers:
    if i == search:
        count += 1

print("occurrences:",count)"""

# 13) find common elements
# find common elements between two lists using sets
list1 = [10,20,30,40]
list2 = [30,40,50,60]

set1 = set(list1)
set2 = set(list2)

common = set1.intersection(set2)

print("common elements:",common)