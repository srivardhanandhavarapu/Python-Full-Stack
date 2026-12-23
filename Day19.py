#pass by reference -->when mutable objects (lists,sets,dict) are passed into the function, changes inside the function affect the original object...
'''
def update(items):
    """ we will assume items as list"""
    #items.append("laptop")
    items.extend(["laptop","power bank","camera")]
cart=["mobile","watch"]
print(update(cart)) #returns none
print(cart) #original list changes
#print(update("vardhan")) #raises attribute error
'''
#Dictionary usage" -> Updating profile
''''
def update(profile):
    """usage of dictionary"""
    profile['branch']="vizag"
students={'names':['sanjay','akash']}
pfs_students={'batches':['pfs-vsp-007','pfs-vsp-006'],
              'students':['python','mysql','aptitude']}
update(students)
print(students)
update(pfs_students)
print(pfs_students)
'''
#passs by value--> Original data will not change,immutable objects
#pass by object reference --> original data will change,immutable objects

#built in functions --> functions which are inbuilt in python
#print(),len(),min(),max(),sorted(),int(),float(),bool(),complex(),str(),list(),tuple(),set(),dict(),input(),eval(),help().....

#print(dir())
#print(dir(__builtins__)) #returns list of builtin functions and errors
#print(help(print))
#print(help(len))

#abs(),chr(),ord()
'''
print(abs(-34)) #returns absolute value of a  numbers
print(chr(67))
print(ord('@')) #returns the ascii value
data=[24,56,78,0]
print(any(data)) #any() --> compares bool(x) fro any value-->true
print(all(data)) #all() --> needs all values to be present
#print(all(none))
print(all([none]))
print(bin(6)) #returns binary object

print(help(enumerate))

data=["akash","ajay","sanjay"]
c= dict(enumerate(data)) #by default it creates a counter object
print(c)

d=dict(enumerate(data,1))
print(d)
'''
#zip --> it combines zmultiple collections into a single collection
'''
data=["sanjay","akash","vijay","ajay","bharath"]
marks=[25,20,23,21,18]
f=dict(zip(data,marks)) #zip checks for length matching
print(f)
'''

