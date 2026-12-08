# year = int(input("Enter a year: "))

# if year % 4 == 0 :
#     print("Leap year")
# else:
#     print("Not a leap year")

# character = input("Enter a letter: ")

# if character in "aeiouAEIOU":
#     print("Vowel")
# else:
#     print("Consonant")

    # level2 

#     # 2
# a =int(input("enter first number:"))
# b =int(input("enter second number:"))
# c =int(input("enter third number:"))
# if a <= b and a <= c:
#     print("smallest =", a)
# elif b <= a and b <= c:
#     print("smallest =", b)
# else:
#     print("smallest = ",c)

# 3
# mark =int(input("enter your mark:"))
# if mark>=90:
#     print("A grade")
# elif mark>=80:
#     print("B grade")
# elif mark>=70:
#     print("C grade")
# elif mark>=60:
#     print("D grade")
# elif mark>=40:
#     print("E grade ")
# else:
#     print("Failed")



# triangle
# a=int(input("enter side 1 :"))
# b=int(input("Enter side 2 :"))
# c=int(input("Enter side 3 :"))

# if a+b>c and b+c>a and a+c>b:
#     if a==b==c:
#         print("equilateral")
#     elif a==b or b==c or a==c:
#         print("isoceles")
#     else:
#         print("scalane")
# else:
#     print("wrong traingle!!!")


# electricity
# units = int(input("Enter units: "))
# if units<=100:
#     bill=units*1.50
# elif units<=200:
#     bill=(100*1.50)+((units-100)*2.50)
# elif units<=300:
#     bill=(100*1.50)+(100*2.50)+((units-200)*4.00)
# else:
#     bill=(100*1.50)+(100*2.50)+(100*4.00)+((units-300)*6.00)
#     print("total bill is :",bill)

# i=1
# sum=0
# while i<=5:
#     sum=sum+i
#     i=i+1
#     print(sum)

#multiplication

# num=int(input("enter a no:"))
# b=int(input("enter a no:"))
# i=1
# while i<=b:
#     print(num,"x",i,"=",num*i)
#     i=i+1

# while using else 
# i=1
# while i<=5:
#     print(i)
#     i+=1
# else:
#     print("finished")

#1
# i=1
# num=int(input("enter a no:"))
# while i<=num:
#     if i==7:
#         break
#     print(i)
#     i+=1

#2
# i=1
# num=int(input("enter a no:"))
# while i<=10:
#     result=num*i
#     if(result>50):
#         break
#     print(num,"x",i,"=",num*i)
#     i=i+1

#3
# i=0
# while i<5:
#     i+=1
#     if i==3:
#         continue
#     print(i)

# num=int(input("enter a no:"))
# while num!=0:
#     print(num)
#     num=int(input("enter a no:"))

#3
# while True:
#    num=int(input("enter a no:"))
#    if num==0:
#         break
#    print(num)

#4
# count=0
# while True:
#    num=int(input("enter a no:"))
#    if num==0:
#         break
#    count+=1
# print("count of numbers entered:",count)

#6 Print numbers from 1 to 20, but skip all even numbers
# num=0
# while num<20:
#     num+=1
#     if num % 2 == 0:
#         continue
#     print(num)

#5
# while True:
#        num=int(input("enter a no:"))
#        if num<0:
#                 break
#        print(num)

#7
# num=0
# while num<20:
#     num+=1
#     if num % 2 != 0:
#         continue
#     print(num)

#8
# num=0
# while num<30:
#     num+=1
#     if num % 3 == 0:
#         continue
#     print(num)

#9
# num=0
# while num<50:
#     num+=1
#     if num % 3 == 0 or num % 5 == 0:
#         continue
#     print(num)

# for i in range(1,11):
#     print(i)

# a=[1,2,3,4,5,6,7,8,9,10]
# num=int(input("Enter the number :"))
# for i in a:
#     print(num,"*",i,"=",num*i)

# print(list(range(20)))
# print(list(range(1,11)))
# print(list(range(10,51)))
# print(list(range(1,13,2)))




# i=0
# num=int(input("enter a number"))
# for i in range(1,101):
#     print(num,"*",i,"=",num*i)


# reverse
# for i in range(10,0,-1):
#     print(i)


# using else 
# for i in range(1,11):
#     print(i)
# else:
#     print("finished")

# break and continue 
# for i in range(1,11):
#     if i==5:
#         break
#     print(i)

# for i in range(1,11):
#     if i==5:
#         continue
#     print(i)

# pass 
# for i in range(1,11):
#     pass
# print("finished")


# nested loop

# colors = ["red", "green", "blue"]
# fruits = ["apple", "banana", "mango"]
# for i in colors:
#     for j in fruits:
#         print(i, j)

#1
# i=1
# while (i<11):
#     print(i)
#     i+=1

#2
# i=10
# while (i>-1):
#     print(i)
#     i-=1

#3
# i=1
# while (i<50):
#     if i% 2 == 0:
#         print(i)
#     i+=1

#4
# i=1
# while (i<50):
#     if i% 2 != 0:
#         print(i)
#     i+=1

#5
# i=1
# while (i<101):
#     print(i)
#     i+=1

#6
# i=5
# while (i<=100):
#     print(i)
#     i=i+5

#7
i=10
while (i<=100):
    print(i)
    i=i+10


























    





    


