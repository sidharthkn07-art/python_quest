# # string sequence of cheracters enclosed in single or double quotes 
# a = "hello"
# print(a)
# print(type(a))
#multiline string stored in triple quotes







# a="hello world"
# print(a)
# indexing accessing individual characters of string using index
# left or right indexing start from 0
# print(a[0])
# print(a[5])
# print(a[6])
# right or left starting from -1

# print(a[-1])
# print(a[-2])

# slicing accessing a range of characters from string using index
# a="hello world"
# print(a[0:5])
# print(a[1:6])
# print(a[1:]) #strat from 1 and rest of the string start with 0
# print(a[1:10:2]) 
# # negative slicing
# print(a[-5:-1]) 

# reverse using  slicing
# print(a[::-1]) # reverse the string

# reverse of number using while and slice 

# immutable data type-string are immutable data type which means
#  we cannot change the value of string once it is created.

# a="hello"
# a[0]="m"
# print(a)
# delete string using del keyword
# a="hello"
# del a
# print(a)

# reverse of number using while and slice
# num=int(input("Enter a number:"))
# rev=0
# while num>0:
#     rev=(rev*10)+num%10
#     num=num//10
# print("Reverse of number is:",rev)

# factorial of number using while loop
fact=1
num=int(input("Enter a number:"))
while num>0:
    fact=fact*num
    num=num-1
print("Factorial of number is:",fact)



