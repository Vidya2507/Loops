#loops()
#for,while.range,break,continue,pass
#for loop
'''a =[10,20,40,50]
for i in a:
    print(i)'''
'''a =[10,20,40,50]
for i in a:
    print(i, end=",")'''
'''a =[10,20,40,50]
for i in a:
    print(i)
print(type(a))
print(type(i))'''

'''a =(10,20,40,50)
for i in a:
    print(i)
print(type(a))

a ={10,20,40,50}
for i in a:
    print(i)
print(type(a))

b = {"year":2026,"month":"july","date":9}
for i in b:
    print(i)
for i in b.keys():
    print(i)
    print(type(i))
    print(type(b))
for i in b.values:
    print(type(i))
    print(type(b))
for i in b.items():
    print(i)
    print(type(b))
    print(type(i))'''
'''a ="codegnan"
for i in a:
    print(i)'''
'''b = [4,5,6,7,8,9]
for i in b:
    print(i)
    print(type(i))
    print(type(b))'''

'''b =["python","c","java","c++"]
for i in b:
    print(i)
    print(type(i))
    print(type(b))'''
'''b =[4+9j,3+2j]
for i in b:
    print(i)
    print(type(b))
    print(type(i))'''
'''b =[True ,False]
for i in b:
    print(i)
    print(type(b))
    print(type(i))'''
'''fruits =["apple","banana","mango"]
b =str(fruits)
print(b.upper())
for i in fruits:
    print(i.upper(),end=" ")'''
'''b =[]
for i in fruits:
    b.append(i.upper())
print(b)'''
'''a =[1,3,5,7,9,"code"]
a.extend("code")'''
#while loop
#continue iteration
'''a =10
while a>1:
    print(a)'''

'''a = 10
while a<1:
    print(a)'''

'''a = 10
while a>1:
    print(a)
    a=a-1'''
'''a = 10
while a>=1:
    print(a)
    a=a-1'''
'''a = 20
while a>3:
    print(a)
    a=a-1'''
'''a = 20
while a>3:
    a=a-1
print(a)'''
'''a =40
while a>5:
    a=a-1
print(a)'''

'''a = 30
while0
while  a>2:
    print(a)
    a-=1'''
'''a = 30
while a>1:
    print(a)
    a-=1

a =1
while a<25:
    print(a)
    a+=1'''
#example on while
#voting
'''while True:
    a = int(input())
    if a>=18:
        print("eligible for vote")
    else:
        print("not eligible for vote")


#even or odd
while True:
    a = int(input())
    if a%2==0:
        print("it is even")
    else:
        print("it is odd")

#leap year
while True
    a = int(input())
    if a%4==0:
        print("leap year")
    else:
        print("is not leap year")'''
#range
#the range  functions returns sequence of numbers , starting from 0 by default and increments by one by one and stops before a specified number
#start -stop -step
'''for i in range(20):
    print(i)'''

'''for i in range(13,35):
    print(i)'''

'''for i in  range(0,30,3):
    print(i)

for i in  range(5,50,5):
    print(i)

for i in  range(2,20,2):
    print(i,end =",")'''

'''marks = int(input("enter the marks"))
if 91<marks<101:
     print("grade-A")
elif 81<marks<91:
    print("grade-B")
elif 70<marks<81:
    print("grade-c")
elif 50<=marks<=71:
    print("grade-d")'''

#grade code
'''marks = int(input("enter the marks"))
if marks in range(91,101):
    print("Grade-A")
elif marks in range(81,91):
    print("Grade-B")
elif marks in range(71,81):
    print("Grade-C")
elif marks in range(50,71):
    print("Grade-D")
else:
    print("Fail")'''
#differnce b/w break and continue,pass
#break statment: it is use to terminated the entire the loop.
#continue statement: it is  skip  the current iteration  and rest of the code will continue.
#pass statment:a pass is anull statement it does nothing but syntically we need.
#break statmennt()
'''a = 10
while a>1:
    print(a)
    a = a-1'''
'''a = 10
while a>1:
    print(a)
    a = a-1
    if a==6:
        break
    print(a)'''
'''for i in range (20):
    if i == 13:
        break#error
    print(i)'''

'''a ="python"
if a=="h":
    break
print(a)'''

'''a ="python"
for i in a:
    if i=="h":
        break
        print(i)'''

#continue
'''a = 20
while  a>5:
    print(a)
    a= a-1'''

'''a = 20
while  a>5:
    print(a)
    a= a-1
    if a ==10:
        continue'''

'''a = 20
while  a>5:
    a= a-1
    if a ==10:
        continue
    print(a)'''

'''for i in range (15):
    if i ==7:
        continue
    print(i)'''

'''a = "python"
for i in a:
    if i=="y":
        continue
    print(i)'''

#pass
#place holder
'''a = 30
while a>10:
    print(a)
    a=a-1
    if a==20:
        pass'''

'''for i in range(40):
    if i ==10:
        pass
    print(i)'''
