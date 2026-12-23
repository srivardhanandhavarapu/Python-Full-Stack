'''
functions are termed as first class objects
anonymus functions: an anonymus function is a nameless function, we use lambda keyword to use it

they are genarally used for short simple ,operations can be written in a single line are also termed as the lambda functions...
they are generally used with fiter(),map() and reduce()

syntax: lambda arguments(s):expression

#create  a function to get the area of rectangle
def rectangle(l,b):
"""Area of rectangle"""
return l*b
print(rectangle(7,5)

area=lambda l,b:l*b
print(f'area of rectangle is {area(7,5)}')
'''
#square of a number --> normal function --> lambda fnction
'''
def square(number):
    """square of a number"""
    return number ** 2
number=int(input())
print(f'square of {number} is {square(number)}')
number=int(input())
square=lambda number : number **2
print(f'square of {number} is {square(number)}')
'''
#find maximum of two numbers
'''
def maximum(a,b):
    """maximum logic"""
    return a if a> b else b
print(maximum(10,35))
maximum=lambda a,b : a if a> b else b
print(maximum(10,35))

#no parameters
greet=lambda :"welcome to vizag"
print(greet())
'''
#filter() used to select elements from an iterable based on a condition
#only the elements that satisfy the condition are returned

#filter(function,iterable)
'''
numbers=[1,2,4,6,7,8,9,10,12,45,67]
#Even numbers --> [2,4,6,8,10,12]
#normal functions
def even(numbers):
    """even number from list"""
    even_list=[]
    for num in numbers:
        if num%2 == 0:
            even_list.append(num)
    return even_list
print(even(numbers))

result=list(filter(lambda num:num%2==0,numbers))
print(result)

odd_result=list(filter(lambda num:num%2!=0,numbers))
print(odd_result)

prices=[500,650,1200,800,900]
#products above 700
result=list(filter(lambda price:price>700,prices))
print(result)
'''
#map() applies transformation to every element ina collection
#map(function,*iterables)
'''
scores=[15,20,19,23]
result=list(map(lambda new_score:new_score+1,scores))
print(result)
d=list(map(int,input().split())) #list of integers
print(d)
'''
#add gst --> 18%
prices=[1000,5000,4500]
final_price=list(map(lambda price:price+(price*0.18),prices))
print(final_price)

#cal length of objects in a collection
subjects=['python','sql','aptitude','softskills']
result=list(map(lambda word:len(word),subjects))
print(result)
