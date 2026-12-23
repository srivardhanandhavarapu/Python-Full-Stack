'''
sets --> a set is an unordered,unindexed collection,all unique values,heterogenous collection ,mutable collection
#A set can contain oly tuples in it but not lists,sets...
we use set() or data inside{} braces
'''
#every built-in datatype is a built-in function
#subjects={}#by default it will be emptty dictionary
'''
subjects=set{}
print(type(subjects))
print(len(subjects))
data=('python','aptitude','sql','ss')
subjects=set(data)
print(subjects)
print(len(subjects))

ids={123,125,126,129,['poll',123]} #type error
'''
#set properties --> Membership,concatination
'''
print(123 in {123,124,125})
ids={123,121,125}
new_ids={126,127}
#total=ids+new_ids #type error
#print(total)
'''
#set is a mutable collection --> methods --> insertion,deletion along with mathematical set operations
'''
marks={45,25,35,20,21}
print(type(marks))
print(len(marks))
marks.add(250)
print(marks)
print(len(marks))
marks.add((12,13,15))
print(marks)
d_marks=[10,5,4,3,6]
marks.update(d_marks) #updates the set within or can take other sequence
print(marks)
print(len(marks))
marks.update("codegnan")
print(marks)
print(len(marks))
#marks.update(1,2,34)#typeerror
#remove(),discard(),pop()
print(marks.remove(45))
print(marks)
#print(marks>remove(4)) #remove will remove the object if exixting else raises keyerror
#discard() removes an element from the set if existing if not it overrides error

print(marks.discard(45))
print(marks.discard(23456789))

marks.discard(20)
print(marks)
#pop()will remove and return an arbitary element from the set
#print(marks.pop())
#print(marks.pop())
#print(marks.pop())
#print(marks.pop()) #returns keyerror as set has become empty

#clear() removes all elements and returns an empty set
marks.clear()
print(marks)
'''
#mathematical set operations --> union(),intersection(),difference().....
a1={12,34,23,45}
a2={3,45,23,12}
'''
a3=a1.union(a2)
print(a3)
print(len(a3))
a4=a1|a2
print(a4)
a5=a1.intersection(a2)
print(a5)
print(len(a5))
a6=a2&a1
print(a6)
a7=a1.difference(a2)#removes common elements from the both sets and returns elements from first
print(a7)
a8=a2-a1 #- is set difference operation
print(a8)
a9=a1.symmetric_difference(a2) #removes common elements from both sets returning all remaining elements
print(a9)
a10=a2^a1
print(a10)
#intersection_update()
a3=a1.intersection_update(a2)
print(a3)
print(a1)
a4=a1.difference_update(a2)
print(a4)
print(a1)
a5=a1.symmetric_difference_update(a2)
print(a5)
print(a1)

print(a1,a2)
a1.add(3)
print(a1,a2)

print(a1.issuperset(a2))
print(a2.issubset(a1))
print(a1.isdisjoint(a2))#returns true only when both sets have NULL intersections
'''
#dictionaries :A dictionary is a collection of key,value pairs,we use {k:v} as syntax,keys must be unique,mutable,ordered,indexed
#through keys cab be strings,numbers(int,float)
'''
data={1:'vinay',
      2:'vijay',
      3:'ajay'}
print(data)
print(type(data))
print(len(data))
print(data[2])
print(type(data[1]))
'''
details={'ids':['cgvi1242','cgv10249',
              'cgvi0224','cgvi0240'],
         'names':['vardhan','harsha',
                  'vinay','teja'],
         'batch':'pfs-vsp-007',
         'place':('vizag','bza','hyd','bngr'),
         'subjects':{'python','aptitude','softskills'}}
print(details)
print(len(details))
print(details.keys())
print(details['ids'])
print(type(details['ids']))
details['ids'].append("cgvi0245")
print(details['ids'])
details['ids'].insert(3,"cgvi0247")
print(details['ids'])
print(details['ids'][:3]) #returns first 3 ids
print(details['ids'][::2])










