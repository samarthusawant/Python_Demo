# function declaration
def fun():
    print ("Samarth")
    print ("Sainath")
fun()
fun()

# addition of two numbers (passing function with argument)
def add(a,b):
    print("Addtion",a+b)
    print("Subtraction",a-b)
    print("Multiplication",a*b)
    print("Division",a/b)
add(20,30)
add(5,5)

# return statement
def name():
    return("My name is samarth")
print(name())


def add():
    a=10
    b=20
    c=a+b
    return(c)
print(add())


def data(name,roll_no):
    print("Name is",name)
    print("Roll no is",roll_no)
data("Samarth",101)