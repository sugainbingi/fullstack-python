# product_price = 5000
# delivery_charges = 100
# total = product_price + delivery_charges
# print(total)

# a=10
# b=3

# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a//b)
# print(a%b)
# print(a**b)

# student = 10
# groups = 2

# print(student//groups)

# followers = 100
# followers += 1
# print(followers)

# saved_password = "abc"
# entered_password = "bc"

# print(saved_password == entered_password)

# balance = 500
# pin_correct = True
# if balance >= 1000 and pin_correct:
#     print("You can withdraw money")
# else:
#     print("You cannot withdraw money")
    
#     num1=float(input("Enter a number: "))
#     num2=float(input("Enter another number: "))
#     operation=input("Enter an operation (+, -, *, /): ")
#     if operation == "+":
#         result = num1 + num2
#         print("Result:", result)
#     elif operation == "-":
#         result = num1 - num2
#         print("Result:", result)
#     elif operation == "*":
#         result = num1 * num2
#         print("Result:", result)
#     elif operation == "/":
#         if num2 != 0:
#             result = num1 / num2
#             print("Result:", result)
#         else:
#             print("Error: Division by zero is not allowed.")
# ##########################################    
# product =input("Enter the product name: ")
# price=int(input("Enter the product price: "))
# quantity=int(input("Enter the quantity: "))
# discount=int(input("Enter the discount percentage: "))
# total_price = price * quantity
# final_bill = total - discount
# print("Product:", product)
# print("Total Price:", total_price)
# print("Final Bill after discount:", final_bill)#

############################################################################

# marks = float(input("Enter your CGPA: "))
# if marks >= 9.0:
#     print("class: A")
# elif marks >= 8.0:
#     print("class: B")
# elif marks >= 7.0:
#     print("class: C")
# else:
#     print("fail")


# age=25
# salary=50000
# if age>30 and salary>40000:
#     print("You are eligible for the loan")
    
# day="sunday"
# if day=="sunday" or day=="saturday":
#     print("Today is a holiday")
    
# def withdraw_money():
#     pin=input("Enter your PIN: ")
#     if pin=="1234":
#         balance=5000
#         amount=float(input("Enter the amount to withdraw: "))
#         if amount<=balance:
#             balance-=amount
#             print("Withdrawal successful. Remaining balance:", balance)
#         else:
#             print("Insufficient balance.")

# for i in range(5):
#     print("Hello, World!")
#     users =["david", "johry", "susan"]
#     for user in users:
#         print("Hello,", user)

# name = "mohan"
# for char in name:
#     print(char)

# count =1
# while count <= 5:
#     print("Count:", count)
#     count += 1

# for i in range(10):
#     if i== 5:
#         continue
#     print(i)

# password = ""
# while password != "abc":
#     password = input("Enter the password: ")
#     print("login successful")
    
#     student=[
#         "ravi",
#         "susan",
#         "rahul"
#     ]
#     student.append("mohan")
#     student.remove("susan")
#     print(student)

# choice = input("Enter your choice:")
# if choice == "1":
#     name = input("Enter your name: ")
#     age = int(input("Enter your age: "))
#     course = input("Enter your course: ")
    
#     student = {
#         "name": name,
#         "age": age,
#         "course": course
#     }
#     students.append(student)
#     print("Student added successfully.")
# elif choice == "2":
#     for student in students:
#         print("Name:", student["name"])
#         print("Age:", student["age"])
#         print("Course:", student["course"])
#         print("--------------------")
#      elif choice == "3":
#     name_to_remove = input("Enter the name of the student to remove: ")
#     break
# else:
#     print("Invalid choice. Please try again.")  

# print(student[-2])
# numbers = (10,20,30,40)
# data = (1,2,3)
# data[0]= 100
# print(data)

# def add(a,b):
#     print(a+b)
#     add(10,10)

# def add(*num):
#     total = 0
#     for i in num:
#         total += i
#     print(total)
#     add(10,20,30,40,50,60)

# def square(x):
#     return x*x
# print(square(16))

# def squareroot(x):
#     return x*x
# print(square(16))

# add= lambda a,b:a+b
# print(add(10,20))

# file=open("student.txt","w")
# file.write("hello")
# file.close()

# print("dta written successfully")

# file=open("student.txt","r")
# data=file.read()
# print(data)
# file.close()

# file=open("student.txt","a")
# file.write("\nhello student")
# file.close()

# print("data appended successfully")

# file=open("student.txt","r")
# print(file.read())
# file.close()

# try:
#     a=10
#     b=0
# except:
#     print("somthing went wrong")

# try:
#     file=open("data.txt")
#     print(file.read())
# except:
#     print("file error")
# finally:
#     print("program completed")

try:
    print(10/2)
except:
    print("error")
else:
    print("success")