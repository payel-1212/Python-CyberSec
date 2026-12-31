#Exercise 1
var1 = 5
var2 = 10
print(var1 + var2)
print(var1 - var2)
print(var1 * var2)
print(var1 / var2)
print(var1 % var2)
print(var1 // var2)
print(var1 ** var2)
print()

#Exercise 2
num = int(input("Enter a number: "))
if(num > 100):
    print("The number is greater than 100")
elif(num < 100):
    print("The number is less than 100")
else:
    print("The number is equal to 100")
print()

#Exercie 3
is_authenticated = True
is_blocked = False 

if is_authenticated is True and is_blocked is False:
    print("Access Granted")

print()

#Exercise 4
ports = [22, 80, 443, 8080]
input_port = int(input("Enter a port number: "))

if input_port in ports:
    print(f"Port {input_port} is allowed")
else:
    print(f"Port {input_port} is not allowed")

print()

#Exercise 5 
logins = int(input("Enter the number of login attempts: "))
if logins == 0:
    print("No activity ")
elif logins >0 and logins <=3:
    print("Normal activity")
elif logins >3 and logins <= 5:
    print("Monitor activity")
elif(logins > 5):
    print("Alert! Suspicious activity detected")
else:
    print("Invalid input")
    
print()

Exercise 6 - Security Access Checker 

username = input("Username: ")
login_attempt = int(input("Login Attempts: "))
Auth_sts = input("Authenticcation Status (True/False): ")
if username == "Admin" and login_attempt <=3 and Auth_sts == "True":
    print("Access Granted :)")
else:
    print("Invalid Credentials.. Access Denied :(")
    