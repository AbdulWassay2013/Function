def add(x,y):
    return x+y
def subtract(x,y):
    return x-y
def multiply(x,y):
    return x*y
def divide(x,y):
    return x/y
print("Please Select the Operation")
print("A. Addition")
print("B. Subtraction")
print("C. Multiplication")
print("D. Division")
choice  = input("Enter Your Choice A,B,C,D ")
n1 = int(input("Enter First Number "))
n2 = int(input("Enter Second Number "))
if choice == "A":
    print("The Addition is ", add(n1,n2))
elif choice == "B":
    print("the Subtraction is ",subtract(n1,n2))
elif choice == "C":
    print("The Multiplication is" , multiply(n1,n2))
elif choice == "D":
    print("The Division is" , divide(n1,n2))
else:
    print("Invalid input")