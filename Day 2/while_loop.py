# While loop garne tarika haru

i =1

while i<10:
    print(i)
    i+=1 

else:
    print("*******Loop terminated*********")



# wap a program to take from the user check whether an age if valid print the age like you are 20 years old

age = int(input("Enter your age:"))
while age<1 or age>100:
    print("This is not valid age.")
    break

else:
    print("Age is valid")