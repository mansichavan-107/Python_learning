# 1) check positive number using raise
"""try:
    num = -5

    if num < 0:
        raise ValueError("negative number not allowed")

    print(num)
except ValueError as e:
    print(e) """

# 2) handle attributeerror
"""try :
    num = 10
    num.append(20)

except AttributeError:
    print("invalid attribute for integer")"""

# 3) handle overflowerror
"""try :
    import math
    print(math.exp(1000))

except OverflowError:
    print("number is too large")"""

# 4) validate marks using raise
"""try:
    marks = 120
    if marks > 100 or marks < 0:
        raise ValueError("marks must be between 0 and 100")

    print("valid marks")
except ValueError as e:
    print(e)"""

# 5) handle exception using generic except
"""try :
    a = 10
    b = 0#
    print(a / b)

except Exception as e:
    print("error:",e) """

# 6) use exception handling in a loop
"""numbers = ["10","20","30","abc"]

for value in numbers:
    try:
        print(int(value))

    except ValueError:
        print("invalid value:",value)  """

# 7) create a custom exception
"""class AgeError(Exception):
    pass
try:
    age = 15
    if age < 18:
        raise AgeError("age must be 18 or above")

    print("valid age")

except AgeError as e:
    print(e)"""

# 8) handle multiple errors in calculator
"""try :
    a = int(input("enter first number:"))
    b = int(input("enter second number:"))
    op = input("enter operator:")

    if op == "+":
        print(a + b)
    elif op == "-":
        print(a - b)
    elif op == "*":
        print(a * b)
    elif op == "/":
        print("/")
    else:
        print("invalid operator")

except ValueError:
    print("enter valid numbers")

except ZeroDivisionError:
    print("cannot divide by zero") """

# 9) exception handling with dictionary
"""try :
    employee = {"name":"rahul","salary":25000,"city":"pune"}

    key = input("enter key:")
    print(employee[key])

except KeyError:
    print("employee detail not found") """

# use try,except,else and finally together
try :
    num = int(input("enter a number:"))
    result = 100 / num

except ValueError:
    print("please enter an integer")

except ZeroDivisionError:
    print("zero is not allowed")

else :
    print("result:",result)
finally: 
    print("excution complrted")                                     

