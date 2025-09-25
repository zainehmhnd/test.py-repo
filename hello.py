def hello():
    name = input("Enter name")
    print("Hello",name)

def box():
    print("*****")
    print("*   *")
    print("*****")

def birthdate():
    print("May 18th, 2007")

def days_of_week():
    print("Sunday")

def operators():
    x = 29
    y = 2
    print("Addition: ",x+y)
    print("Subtraction: ",x-y)
    print("Multiplication: ",x*y)
    print("Division: ",x/y)
    print("Floor Division: ",x//y)
    print("Modulus: ",x%y)
    print("Exponent: ",x**y)

def prompt():
    num1 = float(input("Enter first no: "))
    num2 = float(input("Enter second no: "))

    print("Addition:,",num1 + num2)
    print("Subtraction:,",num1 - num2)
    print("Multiplication:,",num1 * num2)
    print("Division:,",num1/num2)

hello()
box()
birthdate()
days_of_week()
operators()
prompt()