'''
Regular Expressions --> A Regular Expression (RegEx) is a sequence c
characters that defines a search pattern.it is used to search,find,
match,extract,validate and replace text efficiently

Python provides a built-in module --> re -->Web Development,
Data Validation,Data Cleaning and Text Processing..
'''
#\w --> Any word character (letters,underscore,digits) -->[a-zA-Z0-9]
#\d --> Any digit [0-9]
#\W --> Any non word character (spaces,symbols) --> [^a-zA-Z0-9]
#\D --> Any non digit -->[^0-9]
#\s -->any whitespace characters -->[\t\n\r]
import re
'''
text = "Order ID: 4325"
result = re.search(r'\d+',text)
#result = re.search(r'\w+',text)
print(result)
print(result.start())
print(result.group())
print(result.end())

a = "\n"
print(a)
print(len(a))
b = r"\n" #A raw string tells python to treat backlashes (\) also as a character
print(b)
print(len(b))#python treats \ and n as two characters..

#Regular Expression Functtions -->re.match(),re.search(),re.findall()
#re.fullmatch(),re.sub(),re.split()....

#re.match() -->checks whether the pattern matches only at the beggining
#of the string...If the beginning matches -->it returns match object

result = "Hello world"
g = re.match(r"Hello",result)
print(g)
if g:
    print("Match is found")
else:
    print("No match")

#re.search() --> searches the entire string and returns only the first occurance of the pattern
text = "Codegnan is of 9 years old and has 3 branches with 15centers"
result = re.search(r'\d+',text)
#print(result)
#print(result.group())
#re.findall()-->returns all matching patterns as a list
h = re.findall(r'\d+',text)
#print(h)
#print(type(h))
#print(*h)

subjects = "Python 3 Java 21 C++ 23 HTML 5 CSS 3"
#from above case get all tech stack names
#stack = re.findall(r'\w+',subjects)
stack = re.findall(r'[A-Za-z]+',subjects)
print(stack)
versions = re.findall(r'[0-9]+',subjects)
print(versions)

#re.finditer(),re.sub(),re.compile(),re.split()

#re.finditer() --> returns an iterator of match objects.Each match object
#contains info such as -->matched text,starting index,ending index

#We will use it when we need both matched value and its position

text = "Python 45 Aptitude 60 FastAPI 45"
result = re.finditer(r"[A-Za-z]+",text)
print(result)
print(*result)
#print(*result)
for i in result:
    print(i.group(),i.start(),i.end())
#You have text as below get only special characters from it
text = "Python@1213#"
h=re.findall(r"\w+",text)
print(h)
k=re.findall(r"\w+",text)
print(k)
l=re.findall(r"\w+",text)#it returns symbols as\W--> matches it
print(l)

#res.sub() --> it will substitute the given matched pattern replaces the matched text--> replaces all the occurances
text = "I love cat and the cat is in the room,the cat is sleeping."
result = re.sub("cat","dog",text)
print(result)
g = re.sub(r"\s","$",text) #Whatever we have space it will be replaced
print(g)
text = "Python 45days Codegnan9 years"
j = re.sub(r'\d',"**",text)
print(j)
text = "Python 45days Codegnan9 years"
h = re.sub(r'\d', '*', text)
print(h)
text = "Python 45days Codegnan9 years"
j = re.sub(r'\D', '*', text)
print(j)

#re.fullmatch() -->checks whether the entire string matches the given patte
#-->mainly used in data validations such as Email Validation,Mobile Number,
#PAN Validation,Aadhar Validation

result = re.fullmatch(r'\d{10}', "8106429771")
print(result)
print(result.group())
#Mobile Number validation --> Must start witj 6,7,8or 9
#must contain only 10 digits
mobile = input("Enter the mobile number:")
if re.fullmatch(r"^[6-9]\d{9}",mobile):
    print("Valid Mobile Number")
        with open("data.txt","w")as f:
        f.write(mobile)
else:
    print("Invalid Mobile Number")

#Email ID Validation -->
#^ --> beginning of the string
#[A-Za-z0-9._%+-]+ -->Username
#@ --> Mandatory symbol
#[A-Za-z0-9.-]+ Domain names
#\. --> Dot
#[A-Za-z]{2,} --> Domain name extensions (.com,.in,.org etc.,)
#$ -->End of string

email = input("Enter the email:")
if re.fullmatch(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$",
                email):
    print("Valid Email")
else:
    print("Invalid email")

#re.split(),re.compile()
#re.split() ---> splits a string wherever the given pattern matches

text = "apple,banana;orange,grapes:kiwi"
result = re.split(r"[,;:]",text)
print(result)
'''
text = "Python 30 Aptitude 20 SQL 20 Softskills 15 ProblemSolving 15"
pattern = re.compile(r"[A-Za-z]+")
print(pattern)
for i in pattern.findall(text):
    print(i)
for i in pattern.finditer(text):
    print(i.group(),i.start(),i.end())




















