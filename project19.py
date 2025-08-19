lower = int(input("enter the first number for the range : "))
upper = int(input("enter the second number for the range : "))

list = list(range(lower, upper+1))
list2 = []
list3 = []
list4 = []

for i in list:
    list2.append(i ** 2)
    if i % 2 == 0:
        list3.append(i ** 2)
    else:
        list4.append(i ** 2)

print("the new list : ", list2)
print("the even list : ", list3)
print("the odd list : ", list4)