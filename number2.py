#New concept: elif
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
if a > b:
    print("a is greater")
elif a < b:
    print("b is greater")
else:
    print("a and b are equal")

#Entering age
age = int(input("Enter age: "))
if age < 13:
    print("Child")
elif age < 20:
    print("Teenager")
else:
    print("Adult")

#Entering age part 2
age = int(input("Enter age: "))
if age < 2:
    print("Infant")
elif age < 4:
    print("Toddler")
elif age < 13:
    print("Child")
elif age < 20:
    print("Teenager")
elif age < 60:
    print("Senior")
else:
    print("Adult")

#Entering numbers
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
c = int(input("Enter the third number: "))
if a>=b and a>=c:
    print("a is greatest")
elif b>=a and b>=c:
    print("b is greatest")
else:
    print("c is greatest")

#Student grade
grade = int(input("Enter grade: "))
if grade > 90:
    print("A")
elif grade > 75:
    print("B")
elif grade > 65:
    print("C")
elif grade > 55:
    print("D")
else:
    print("Fail")

#Equalateral triangle
side1 = int(input("Enter the first side: "))
side2 = int(input("Enter the second side: "))
side3 = int(input("Enter the third side: "))
if a==b and b==c:
    print("equilateral triangle")
elif a==b or b==c or c==a:
    print("Isosceles triangle")
else:
    print("Scalene traingle")

#Print numbers 1 to 5
i = 1
while i<=5:
    print(i)
    i = i+1

#Print numbers 1 to 10
i = 2
while i<=10:
    print(i)
    i = i+2

#Print numbers
i = 1
while i<=5:
    print(i*i)
    i = i+1

#Print numbers 
i = 5
while i>=1:
    print(i)
    i = i-1

#Program to print multiplication table of 5
i = 1
while i<=5:
    print("5 * ", i, "=", 5 * i)
    i = i+1