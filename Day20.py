#Built in functions -->Functions which are in built in pthon
#abs(),any(),all(),bin(),bool().........

#dir(__builtins__) -->enumerate(),zip()
details=['codegnan','vardhan','pfs-vsp-007']
'''
0 : codegnan
1 : vardhan
2 : pfs-vsp-007

for i in details:
    print(details.index(i),':',i)

for i in range(len(details)):
    print(i,':',details[i])
    
for i,j in enumerate(details):
    print(f'{i}:{j}')
'''
#enumerate() will create a counter object for an iterable
#zip()will combine multiple iterables into a single iterable
'''
data=['ajay','sai','sanjay']
marks=(20,25,24)
#place=('vizag','vjwda','hyd')
details=dict(zip(data,marks)) #if we take one more iterable it raises value error
print(details)

emails=input().split()
print(emails)
for email in emails:
    print(email.split('@')[1])
orders = list(map(int,input().split()))
print(orders)
'''
#eval()--> you can take any input --> dict
'''
salaries=eval(input("enter the salaries:"))
print(salaries)
print(type(salaries))
print(int(4.56))
print(round(4.56)) #round() it will round off to next decimals/nearest value
print(round(4.567,2))
'''
#function is termed as first class object
#recursive functions --> a function calling itself, where it makes the smaller problem is broken into multiple times....
#depends on two cases --> base case(it indicates when to stop recursion)
                      #--> recursive case (it makes the problem to be repeated)
'''
syntax:
def function():
    if base_condition:
        return
    function()  #we write our recursive
function()
'''
#factorial approach using recursion
'''
def factorial(n):
    """recursive approach"""
    if n==0 or n==1:
        return 1
    elif n<0:
        return "no -ve values only +ve values to be accepted"
    else:
        return n*factorial(n-1)
    
n=int(input("enter a value:"))
print(factorial(n))
'''
#som of natural numbers using recursive logic
#5 -->15 1+2+3+4+5

def add(n):
    """recursive approach"""
    if n==0 or n==1:
        return 1
    elif n<0:
        return "no -ve values only +ve values to be accepted"
    else:
        return n+add(n-1)
    
n=int(input("enter a value:"))
print(add(n))
























