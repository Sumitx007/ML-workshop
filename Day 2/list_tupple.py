# list and tupple

list = [1, 2, 3, 4, 5, "python", "ai"]
print(type(list))

print(len(list))


tupple = (1,2,3, "machine", "learning")
print(type(tupple))



# print(list[0])

for i in enumerate(list):
    print(i)


# append adds the element to the last of the index
list.append(7)
print(list)

#to add the element to the desired index.
list.insert(0, "first")
print(list)

# remove in list
list.remove(5)
print(list)

list1 = [1, 2, 3, 4, 5, 6, 2]
list1.remove(2)
print(list1)


# remove inn desired index using pop
# yesley index to aadhar ma remove garxa
list1.pop(1)
print(list1)

print(list + list1)



# we cannot perform any action like this in tuple because it is not mutable     BUTTTTTTTTT

tuple1 = (1,2,3,4,5)
tuple2 = (6,7,8,9)
tuple3 = tuple1 + tuple2
print(tuple3)

# list comprehension
# list_num = [1, 2, 3, 4, 5]
# list_square = []
# for i in list_num:
    # j=i**2
    # list_square.append(j)
# print(list_square)
list_num = [2, 3, 4, 5, 6, 7]
squared = [i**2 for i in list_num]
print(squared)


# 1 to 20 range ma even number find out

even_num = [i for i in range(1, 21) if i%2 == 0] 
print(even_num)

#dictionary in python
dict1 = {"first": 1, "second": 2, "third": 3}
print(type(dict1))
print(dict1)

print(dict1.keys()) #yesley chai ya ko string variable lai print garxa
print(dict1.values())  #yesley chai tesko value lai

dict1["fourth"] = 4
print(dict1)


for i in dict1.items():
    print(i)

dict2 = {"Subject": ["Python", "java", "c++", "Rust"], "Marks": [67, 43, 42, 53]}
print(dict2)

for i in dict2.items():
    print(i)