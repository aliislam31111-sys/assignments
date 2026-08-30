def add(a,b):
    return a+b
def subtract(a,b):
    return a-b
def multiply(a,b):
    return a*b
def divide(a,b):
    return a/b
def is_positive(num1):
    if num1>0:
        return True
    else:
        return False
num1=15
num2=20
print(f"Addition:{add(num1,num2)}")
print(f"Subtraction:{subtract(num1,num2)}")
print(f"Multiplication:{multiply(num1,num2)}")
print(f"Division:{divide(num1,num2)}")
test_number=add(num2,num1)
if is_positive(test_number):
    print(f"The Result {test_number} is a positive number! Great job.")
else:
    print(f"The Result {test_number} is not positive.")