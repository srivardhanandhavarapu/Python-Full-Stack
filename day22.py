'''
# Nested List Comprehensions --> One inside another
# [expression for i in iterable]
colors = ['Red', 'Blue', 'White']
sizes = ['S', 'M', 'L', 'XL']
dress = [(color, size) for color in colors for size in sizes]
print(dress)
d = [(i, j) for i in range(1, 5) for j in range(1, 5)]
print(d)
print(*d)
'''
#Multiplication table pattern
data = [i*j for i in range(1,11) for j in range(1,11)]
#print(data)
'''
for table in data:
    print(table,end=" ")

print(*data)
#get the table pattern in vertical order

#Nested Comprehensions with if condition
#Syntax:[expression for i in iterable1 for j in iterable2 if condition]
data = [(i,j) for i in range(1,4) for j in range(1,4) if i!=j]
print(data)
f = [i*j for i in range(1,4) for j in range(1,4)if i!=j]
print(f)
print(*f)

# Nested Comprehension with if-else usage
# [true_value if condition else false_value
#  for item1 in iterable1 for item2 in iterable2]

week_1 = [15, 20, 21, 22, 18, 19]
week_2 = [23, 19, 25, 22, 18, 25]

result = ["Improved" if x < y else "Lagged" for x in week_1 for y in week_2]
#print(result)
#make sure to check the braces and closures
#In the above case if we replace [] braces with () --> wedont get tuple
# Generators

# result = ("Improved" if x<y else "Lagged" for x in week_1 for y in week_2)
# print(result)

# Generator --> It is a special function, which produces one value at a time
# We use yield keyword
def fname():
    """Doc string"""
return value(s)
fname()
def fname():
    """Doc string"""
    yield value1
    yield value2
    yield value3
fname()
def func():
    # Normal Function
    return [1, 2, 3, 4, 5]
# return "Lokesh"
# A function can have return with multiple values
# print(func())
data = func()
for i in data:
    print(i)

def func():
    """Generator Function"""
    yield 1
    yield 2
    yield 3
# print(func())
b = func()
print(next(b))
print(next(b))
print(next(b))
print(next(b))

#topIteration is raised when all generator values are fetched.
def display():
    """Subjects Covered"""
    yield ["Python",45,"paperbased Exams"]
    yield ["Aptitude",65,'Weekly Exams']
    yield ["Softskills",60,"Activities"]
    yield ["Frontend",45,"Projects"]
    yield ["FASTAPI",45,"integration"]
print(display())
g = display()
print(f'subject alloted is {next(g)}')
print(f'sunject alloted is {next(g)}')
print(f'sunject alloted is {next(g)}')

week1 = (10, 14)
week2 = (15, 20)
result = ("Improved" if x < y else "Lagged"
          for x in week1
          for y in week2)
g = result
print(next(g))
print(next(g))
print(result)
'''
#Exception Handling
#Exception isan event that occurs during the execution of a program
#which disrupts its normal flow
#TypeError, Valueerror,indexerror,Attribute,keyerror,zeroDivisionError
#we will be using try,except and finally
'''
Syntax:
try:  # You write code which may cause an error
   #code that raise an exception
except exceptionType:
  #code to handle the exception
'''
#Basic Exception hnadling
a,b = 5,3
try:
    result = a/b
    print(f'Answer is {result}')
except Exception as e:
    print(f'Error is {e}')
    
    


