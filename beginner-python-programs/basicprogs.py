#program 1
print("hello world ")
print(234)
print(23.4)
print('quote me on this ')
print("quote me on this ")

#calculator program
a=int(input("enter the first number "))
b=int(input("enter the second number "))
c=a+b
print("the sum is ", c)
c=a-b
print("the differnce is ", c)
c=a*b
print("the product is ", c)
c=a/b
print("the quotient is ",c)
#Get an integer answer from division operation. Also get remainder of a division operation in the output 
a=28
b=4
c=a//b
print("The integer quotient is ",c)
c=a%b
print("The remainder is ",c)

#Calculate 4^3, 4^10, 4^29, 4^150, 4^1000
a=4
b=3
c=a**b
print("4^3 is ",c)
b=10
c=a**b
print("4^10")

a = int(input("enter the text number you want to combine with the text "))
print("combining text and number " + str(a))

#checking if the number is even or odd 
a=int(input("enter the number to check if it is even or odd " ))
if a%2==0:
    print("the number is even ")
else:

    print("the number is odd ")

#calulating the sum of the numbers using while loop between 0 to 10 
i=0
sum=0
while i<=10:
    sum=sum+i
    i=i+1
print("the sum of the numbers between 0 to 10 is ", sum)
sum=sum+i
i=i+1
print("the sum of the numbers between 0 to 10 is ", sum)

#Accept 5 integer values from user and display their sum.
i=1
sum=0
while i<=5:
    a=int(input("enter the numbers "))
    sum=sum+a
    i=i+1
print("the sum of the numbers is ",sum )
