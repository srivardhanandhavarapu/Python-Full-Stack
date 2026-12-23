'''
Time,Datetime modules along with re module..
'''
#time module ---> it helps to get the basic time functionalities like script execution time and along with current time and so on
import time
#print(dir(time)) # returns the list of all available methods
#print(time.time()) #seconds since epoch time 1st jan 1970.
#Task:Execution time
'''
start = time.time()
for i in range(1000):
    print(i**2)
end = time.time()
print(f'Time taken for execution is {(end-start)*1000} milliseconds')
#Current time --> ctime()
print(time.ctime()) #returns in string format
print(time.localtime())
result = time.localtime()
print(result)
d = result.tm_wday #day of the month
m = result.tm_mon
y = result.tm_year
print(f'today is {d}-{m}-{y}')

#Datetime modules -->date and time functionalities,String Formatting
import datetime
#print(dir(datetime))

#Working with dates -->datetime module --> dateclass
from datetime import date
t = date.today()
print(t)
print(f'Today"s date is {t}')

#Creating a specific date
desired = date(2027,12,5)
print(f'Specific date is : {desired}')

#Extract year,month,day
#print("Year is",t.year)
#print("Month is",t.month)
#print("Day is:",desired.day) 

#Find the day of week
print("Weekday (0-Monday,6-Sunday):",t.weekday())
print("Weekday (0-Monday,6-Sunday):",desired.weekday())
print("ISO Weekday (1-Monday,7-Sunday):",t.weekday())
#Working with time --> datetime --> time
from datetime import time
#Create a specific time
sp_time = time(17,20,35)
print(f'specific time :',sp_time)
#Extracting hours,minutes
print("Hour:",sp_time.hour)
print("Minute:",sp_time.minute)
#print(time.tzname("IST"))
'''
#we can work with both date and time classes from datetime module
from datetime import datetime
now = datetime.now()
print("Current date and time is:",now)













