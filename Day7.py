'''
Sequences --> Strings,lists,tuples,sets,frozensets,dicts

Strings --> A string is a groupof characters, it is immutable,ordered,indexed collection.we can denote it in single,dounle or triple quotes...

data=''#empty string
print(type(data))
print(len(data))
'''
#Operations --> concatenation,repetition,indexed,slicing,membership
#cocatenation--> combining multiple string
'''
sub1="python"
sub2="MYSQL"
print(sub1+sub2)
print(sub1+','+sub2)
print(sub1+'<->'+sub2)
'''
#repetition --> String can be repeated any numbeer of times with a valid int
'''
print("*")
print("*"*10)
name="vardhan";place="vizag"
print(f'{name*10}*')
print(f'---->{name} is in ---->{place}')
'''
#membership --> in,not in
'''
print("jay" in "Ajay")
print("Jay" in "Ajay")#returns false
'''
#indexing --> accessing each position (index) in an object
#it starts at 0 and ends at len(obj)-1
'''
name="vardhan"
print(len(name))
#Traversing the elements --> postive indexing
print(name[4])
print(name[6])
#print(name[18]) #index error
#negative indexing --> starts from back it is denoted as -1 to len(obj)
print(name[-1])
print(name[-3])
#print(name)[-12]) #index error
print(name[-0])
'''
#Slicing --> we access group of characters -->[start:end] start is included,end is excluded (len(obj)-1)
'''
name="vardhan"
print(len(name))
print(name[:])
print(name[0:])
print(name[0:4])
print(name[:4])
print(name[4:24]) #returns till end of string
print(name[24:]) #returns empty
print(name[5:1]) #returns empty string as postive slicing lower index to higher index
#name[2]="codegnan" #Strings are immutable
print(name[-1:]) #returns only last character 
print(name[-5:-1]) #same including negative indices with same symbols lower to higher index
print(name[:-5])
print(name[3:-1])
'''
#Striding --> [start:end:step] --> now we can specifically get desired characters in an interval
'''
name="vardhan"
print(len(name))
#print(name[::0]) #returns Valueerror
print(name[::1]) #returns complete string
print(name[::2]) #skips each alternate element from beginnng
print(name[::3])
place="visakhapatnam"
print(place[:4])
print(place[7:])
print(place[-6:])
print(place[1:7:2]) #first perform [1:7] then skip one element in it
print(place[2:18:5])
print(place[1:-2:2])
#what if we give -1 in interval
print(place[::-1]) #this helps to return in reverse order
print(place[::-2]) #this skips one element in reverse order
print(place[1:9:-2])
print(place[-9:-1:1])
'''
#Built-in functions --> type(),len(),min(),max(),ord(),chr(),sorted()
password="admin123"
print(len(password))
print(type(password))
print(min(password)) #min() returns min obj in collection
#ASCII values follows
print(ord('A'))
print(ord('a'))
print(ord('z'))
print(chr(120))
print(sorted(password))


















