#Exercise 1
ip_address = ["192.168.1.1", "192.168.1.2","192.168.1.3", "192.168.1.4","192.168.1.5"]
ip_address.append("192.168.1.6")
ip_address.remove("192.168.1.3")
print(ip_address)
print()

#Exercise 2
list_ports  = [22, 80, 443, 8080, 3306]
user_input = int(input("Enter a port number: "))
if user_input in list_ports :
    print("Port number is in the List")
else:
    print("Port number not found in the list")
print()

#Excercise 3
tup = ("168.192.1.1", 234 ,"TCP")
for t in tup:
    print(t)
print()

#Exercise 4
ip1 ={"192.168.1.1", "192.168.1.2", "192.168.1.3"}
ip2 ={"192.168.1.2", "192.168.1.4", "192.168.1.5"}
print(ip1|ip2)
print(ip1&ip2)
print(ip1-ip2)
print(ip2-ip1)
print()

#Exercie 5
dict_usr = {
    "username" : "Admin",
    "Password_Status" : "Active",
    "Role" : "Administrator",
    "LOGIN_ATTEMPTS" : "5"
}
for  key,value in dict_usr.items():
    print(key, ":", value)
print()

#Exercise 6
list_5 = [{"user":"Admin", "log": 5}, {"user":"Guest", "log": 2}, {"user":"Root", "log": 10},{"user":"Operator", "log": 3}, {"user":"Manager", "log": 7}]
for  i in list_5:
    if i["log"] > 3:
        print(i["user"], ":", i["log"])
print()

#Exercise 7
list1 = ["192.168.1.1", "192.168.1.5", "192.168.1.8","192.168.1.10"]
list2 = ["192.168.1.1", "192.168.1.4", "192.168.1.8","192.168.1.6"]

print("Common IP addresses: ")
set1 = set(list1)
set2 = set(list2)
print(set1&set2)