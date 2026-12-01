# 1) divion by zero
# write a program to divide two numbers and handle zero division error
"""try:
    a = 10
    b = 0
    print(a / b)

except ZeroDivisionError:
    print("can not divide by zero")"""

# 2)  value error
# take input from the user and convert it into an integer. handle value errot
"""try:
    num = int(input("enter a number:"))
    print(num)

except ValueError:
    print ("please enter a valid number")"""

# 3) finaaly block
# write a program to divided two numbers and print a message using finally.
"""try :
    a = 20
    b = 5
    print(a / b) 

except ZeroDivisionError:
    print("cannot divided by zero")

finally:
    print("program completed") """

# 4) multiple elements
# handle zero divison erroe and value error in one program
"""try:
    a = int(input("enter first number:"))
    b = int(input("enter second number:"))
    print ( a /  b)

except ZeroDivisionError:
    print("cannot divided by zero")

except ValueError:
    print("enter only numbers")

finally:
    print("thank you")"""

 # 5) list index error
 #  create a list of 5 numbers.handle index error if the user enters an invalid index.
"""try:
 numbers = [10,20,30,40,50] 
 index =   int(input("enter index:"))

 print(numbers[index])  

except IndexError:
 print("index is not available")

except ValueError:
 print("enter a valid index")"""

# 6) file not found error
# open a file named student.txt handle file not found error using finally
"""try:
    file = open("student.txt","r")
    print(file.read())

except FileNotFoundError:
    print("file not found")

finally:
    print("file operation completed")"""

# 7) dictionary key error
# create a dictonary and handle key error
"""try :
    student = {"name":"mansi","age":21,"city":"pune"}

except KeyError:
    print("key not found")  

finally:
    print("execution completed") """

# 8) type error
# add an integer and a string.handle typeerror
"""try :
    a = 10
    b = "python"

    print( a + b)

except TypeError:
    print("cannot add integer and string")

finally:
    print("program completed")"""

# 9) multiple operatons
# take two numbers and perform addition,substraction and multiplication. handle valueerror
"""try :
    a = int(input("enter first number:"))
    b = int(input("enter second number:"))

    print("addition:",a + b)
    print("substraction:",a - b)
    print("multiplication:",a * b)

except ValueError:
    print("please enter valid numbers")

finally:
    print("thank  you") """

# 10) complete exception handling
#  write a program that accepts two numbers, perfforms division,handles valueerror and zerodivisionerror,and use finally
"""try:
    a = int(input("enter first number:"))
    b = int(input("enter second number:"))
    result = a / b

    print("result:",result)

except ValueError:
    print("please enter numbers only")

except ZeroDivisionError:
    print("cannot divide by zero ")

finally:
    print("execution completed")"""

# what is try block?
# the try block contains code that may generate an exception
"""try :
    print(10 / 0) 
except:
    print("error occured") """

#  what is except block?
# the except block handles the exception that occurs in the try block
"""try:
    a = 10 / 0
except ZeroDivisionError:
    print("can not divide by zero")"""

# what is finally block
# the finally block always executes whether an exception occurs or not,provided normal program termination continues.
"""try:
    print("hello")
finally:
    print("finally executed")"""

# what is else block
# the else block excutes only when no exception occurs in the try block.
"""try :
    a = 10
    b = 5
    print( a / b)

except ZeroDivisionError:
    print("error")

else:
    print("no error occured") """

 # what is zerodivisionerror?
 # it occurs when we divide a number by zero.
"""try: 
    print(10 / 0)
except ZeroDivisionError:
    print("cannot divide by zero")"""

# what is value error
# it occurs when a function receives a value of the correct type but an inappropriate value.
"""try :
    num = int("hello")

except ValueError:
    print("invaid value")"""

# what is type error
# it occurs when we perform an operation on incompatible data types
"""try:
    print(10 + "python")
except TypeError:
    print("invalid data type") """

# what is index error
# it occurs when we access an index that does not exist in list or tuple.
"""try:
    a = [10,20,30]
    print(a[5])
except IndexError:
    print("index not found")"""

# what is keyerror
# it occurs when we access a dictionary key that does not exist.
"""try:
    student = {"name":"mansi"}
    print(student["age"])
except KeyError:
    print("key not found") """

# what is filenotfound error
# it occurs when we try to open a file does not exists.
"""try:
    file = open("demo.txt","r")
except FileNotFoundError:
    print("file not found")"""

# can we use multiple except blocks?
# yes,we can use multiple except blocks to handle different exceptions.
"""try :
    a = int(input("enter number:"))
    b = int(input("enter number:"))
    print( a / b)
except ValueError:
    print("invalid input")

except ZeroDivisionError:
    print("can not divide by zero")"""

# can we try without except?
# yes , we can use try with finally without except.
"""try:
    print("hello python")
finally:
    print("completed") """

# what is nested try-except
# when we write one try - except block inside another try except block,it is called nested try-except.
"""try:
    print("outer try")
    try:
        print(10 / 0)

    except ZeroDivisionError:
        print("inner exception")

except Exception:
    print("outer exception")"""

# what is raise keyword
# the raise keyword is used to manually raise an exception
try :
    age = 15

    if age < 18:
        raise ValueError("age must be 18 or above")

except ValueError as e:
    print(e)    




   




