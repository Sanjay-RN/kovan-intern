'''print("sanjay")
print("i am 20")'''

'''msg=input("enter a msg")
print(msg)'''

'''str="50"
print(int(str))'''



'''num=int(input("enter a num"))
if num<0:
    print("it is a negative number")
elif num>0:
    print("it is a positive number")
else:
    print("it is neither positive nor negative")'''




'''a=int(input("enter a number"))
b=int(input("enter another number"))
if a>b:
    print("biggest num is:" ,a)
else:
    print("biggest num is:" ,b)'''


'''a=int(input("enter a num"))
b=int(input("enter another num"))
print("1. add")
print("2. sub")
print("3. mul")
print("4. div")

choice= input(" enter u r choice:")
if choice=="1":
    soln1 =a+b
    print(soln1)
elif choice=="2":
    soln2 =a-b
    print(soln2)
elif choice=="3":
    soln3 =a*b
    print(soln3)
elif choice=="4":
    soln4 =a/b
    print(soln4)'''

'''a="hello"
print(a[0])
print(a[-1])'''

'''age=int(input("enter u r age :"))
if age>=18:
    print("eligible to vote")
else:
    print("not eligible to vote")'''


'''mark=int(input("enter mark"))
if mark<=100 and mark>80:
    print(" A grade ")
elif mark<=80 and mark>60:
    print("B grade")
elif mark<=60 and mark>40:
    print("C grade")
elif mark<=40 and mark>=0:
    print("u grade , redo")
else:
    print("enter valid number")'''

"""p=(input("enter a password"))
score = 0
if len(p) >= 8:
    score += 1
if any(c.isupper() for c in p): 
    score += 1
if any(c.islower() for c in p):
    score += 1
if any(c.isdigit() for c in p):
    score += 1
if any(not c.isalnum() for c in p): 
    score += 1

if score <= 2:
    print("Weak password")
elif score <= 4:
    print("Medium password")
else:
    print("Strong password")"""

'''
lines = ["hlo",
         "i am a CIT student",
         "i love adventure and exploring"]
line_count = 0
word_count = 0
for line in lines:
    line_count += 1
    words = line.split()
    if len(words) > 0:
        word_count += len(words)
    else:
        pass 
print(f"Total Lines: {line_count}")
print(f"Total Words: {word_count}")'''

'''a=int(input("enter a number"))
b=int(input("enter another number"))
if a>b:
    print("biggest num is:" ,a)
else:
    print("biggest num is:" ,b)'''


'''a=int(input("enter a num"))
b=int(input("enter another num"))
print("1. add")
print("2. sub")
print("3. mul")
print("4. div")

choice= input(" enter u r choice:")
if choice=="1":
    soln1 =a+b
    print(f"{a} + {b} =", soln1)
elif choice=="2":
    soln2 =a-b
    print(f"{a} - {b} =", soln2)
elif choice=="3":
    soln3 =a*b
    print(f"{a} * {b} =", soln3)
elif choice=="4":
    soln4 =a/b
    print(f"{a} / {b} =", soln4)
else:
    print("cannot divide by zero")'''




'''a= int(input("enter a num"))
b=int(input("enter the exponent"))
res=a**b
print(res)'''


'''a= input("enter 3 numbers")
print(max(a))'''

'''print(round(3.7132312))'''

''''a="welcome"
print(a[0:4])'''


'''a="welcome"
print(a[: :-1])'''



'''a="welcome"
print(a[: :2])'''

'''a="sanjay"
print(a.upper())'''


'''a="sanjay"
print(len("a"))'''
