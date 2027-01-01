#Exercise 1
def greet():
    print("Hello!! Welcome to python fundamentals")
greet()
greet()
greet()
print()

#Excercise 2
def add(a,b):
    return a+b
result = add(10,20)
print(result)
print()

#Exercise 3
def square(n):
    return n*n
result2= square(5)
print(result2)
print()

#Exercise 4
def student(name, course="BCA"):
    print("Name: ", name)
    print("Courese: ", course)
student("Rishabh")
student("Payel", "Python Fundamentals")
print()

#Exercise 5
def total(*numbers):
    sum =0
    for num in numbers:
        sum += num
    return sum
result3 = total(10, 20, 30, 40, 50)
print(result3)
print()

#Execise 6
def fact(n):
    if n == 0:
        return 1
    return n *fact(n-1)

result4 = fact(5)
print(result4)
print()

#Exercise 7
def authentication(username , status):
    if username == "admin" and status == "true":
        return True
    else:
        return False
    
username = input("Enter username: ")
status = input("Enter status (true/false): ")

if authentication(username, status):
    print("Authentication Successful")
else:
    print("Authentication Failed")