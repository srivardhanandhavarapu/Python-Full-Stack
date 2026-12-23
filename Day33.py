'''

oop -> Object oriented programming it is a paradigm that organiezs softwre design around objects rather than functions and logic...
An object is an entity which consists of
--> Attributes(data) --> properties or characteristics of the object
--> methods(behaviour) :functions or actions that object can perform

oop focues on creating reusable,scalable,modular and maintainable code..

A class is a blueprint of an object

features of oop --> Encapsulation,inheritance,polymorphism and abstraction...

Syntax:
class Class_Name:
      """Doc String"""
      attributes(variables)
      ............
      ............
      def fname(self): #behaviour
      .........
      .........
      ......
obj = Class_Name()
'''
#wooden chair -> chair as object,class (blueprint which includes complete dimensions), carpenter --> user,materials,wood --> memory
#Ecommerce platform --> mobiles,laptops --> proce,features,reviews
#we define methods --> features(),price(),reviews()

#E-Commerce products Class
'''

class Product:
    """Product class with attributes and methods"""
    name="laptop"
    price=50123.45
    quality=10
    #methods(Functions)
    def display():
        print(f'product name is {name},price is {price} and \
              quality is {quality}')
#An object is an instance of an class
product1=Product()
print(product1)
print(product1.name,product1.price,product1.quantity)
product1.display()
product2=Product()
product2.display() #Result is same as we Have Taken Class Variables
#Modifying attributes
product2.name ="Iphone"
product2.price = 55000
product2.quantity =2
product2.display()

class Product:
    """usage of class with Attributes"""
    platform="AMAZON" #Class attribute
    def store_products(self,name,price):
        self.name=name
        self.price=price
    def display_products (self):
        print(f"Product Name is {self.name}")
        print(f"Product Price is {self.price}")

Mobiles = Product()
print(dir(Mobiles))
print(Mobiles.platform)
Mobiles.store_products("Iphone",55000)
Mobiles.display_products()
Mobile2 = Product()
Mobile2.store_products("Nokia",10000)
Mobile2.display_products()
print(Mobiles.__dict__)
print(Mobile2.__dict__)

#Take Dynamic data from user
for i in range(5):
    name=input("Enter the product name:")
    price = float(input("enter the price:"))
    Mobiles=Product()
    Mobiles.store_products(name,price)
    Mobiles.display_products()
    print(Mobiles.__dict__)
static methods...

class Students:
    """Student Details of PFS-VSP-OO7 batch"""
    batch="PFS-VSP-007"
    def student_details(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display_details(self):
        print(f'Stuudent name is  {self.name}')
        print(f'Student is from {self.place} and age is {self.age}')
#Create the object
        
st1=Students()
print(f'Student belong to {st1.batch}')
st1.student_details("Sanju",25,"Vizag")
print(st1.age,st1.place,st1.name)
st1.display_details()

st2=Students()
st2.student_details("Saketh",22,"HYD")
st2.display_details()
print(st1.__dict__)
print(st2.__dict__)

st3=Students()
st3.student_details("Deepak",22,"Vizag")
st3.display_details()
print(st3.__dict__)
'''
#A constructor - is used to automatically initialize and object's
#attributes and set up its initial state the moment it is created from the class
#--> we are gonna use by __init__()
#to have running automatic setup tasks,reducting repetitive code...
'''
class Students:
    """Student Details of PFS-VSP-OO7 batch"""
    batch="PFS-VSP-007"
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display_details(self):
        print(f'Stuudent name is {self.name}')
        print(f'Student is from {self.place} and age is {self.age}')

#Create the object
st1=Students("bala",21,"vizag")
print(st1.name,st1.age,st1.batch)
st1.display_details()
st2=Students("vinay",25,"hyd")
st2.display_details()
'''
#types of methods --> Instance methods
#instance methods work with instance attributes(self)
#inside a class that operates on a specific object(instance of a class)
#all methods below constructor --> instance ethods
#While(__init__()) --> sets up an object creation,instance methods define what that object can do afterwards
'''
class bankaccount:
    """understand the usage instance methods"""
    place="vizag"
    def __init__(self,owner,balance):
        self.owner=owner
        self.balance=balance
    #instance methods
    def deposit(self,amount):
        if amount <=0:
            raise valueerror("deposit cannot be negative")
        self.balance += amount
    def withdraw(self,amount):
        if amount <=0:
            raise valueerror("withdraw must be positive")
        if amount > self.balance:
            raise valueerror("insufficient funds")
        self.balance -= amount
    def summary(self):
        return f"{self.owner}:{self.balance}"
user1 = bankaccount("vardhan",2000)
print(user1.summary())
#print(user1.withdraw(2500))
#print(user1.summary())
user1.deposit(100)
print(user1.summary())
print(user1.withdraw(500))
print(user1.summary())
'''

#classmethods --> we need to use@classmethod,work with class attributes using cls, it is bounded to the class rather than istance
#we use cls as its first parameter...
'''
class product:
    discount=10 #class attribute
    @classmethod
    def set_discount(cls,new_discount):
        cls.discount-=new_discount #modifying the class attribute
print(product.discount)
print(product.set_discount(15))
print(product.discount)
'''
#staticmethods --> t is a function placed inside a class
#for organization that receives neither self not cls automatically plain modulelevel function,it is mainly used for format and rule
#checks,small calculations --> @staticmethod
'''
class product:
    @staticmethod
    def is_expensive(price):
        return price > 30000
print(product.is_expensive(20000))
print(product.is_expensive(50000))
'''

#casestudy --> ecommerce product class with attributes and methods
class product:
    discount = 5 #class attribute (default discount for all products)
    def __init__(self,name,price,quantity):
        self.name=name
        self.price=price
        self.quantity=quantity
    def apply_discount(self):
        """instance method"""
        self.price-=self.price*(self.discount/100)
    @classmethod
    def update_discount(cls,new_discount):
        """class method:update discount for all products"""
        cls.discount=new_discount
    @staticmethod
    def is_available(quantity):
        """static method:checks it product is available"""
        return quantity > 0
#creating product instance
p1=product("laptop",50000,10)
p2=product("phone",20000,5)
print(p1.__dict__)
#apply discount
p1.apply_discount()
print(p1.price)
print(p1.__dict__)
#update discount
product.update_discount(10)
p2.apply_discount()
print(p2.price)
print(p2.__dict__)
#check product quantity
print(product.is_available(p1.quantity))









