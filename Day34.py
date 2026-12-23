'''
Encapsulation --> it is one of the key fatries of oop -> it actually bundles the attributes (data) and methods (functions) into a
whole single unit (class). it helps to maintain data integrity,privacy,maintainability,security... it restricts the direct external
access to prevent modifications

Types of attributes:
public --> can be accessible anywhere inside and outside the class
protected --> we wanted to make it for internal use. it can be accessibe even outside the class also
private --> hidden cannot be accessed directly


for usage of above attributes we use undescore notation...
'''
#usage of public attributes
'''
class users:
    """public attributes usage"""
    def __init__(self,name):
        self.name=name #public attribute
    def display(self):
        return f'{self.name} is a student of pfs-vsp-007 batch'
user1=users("vardhan")
print(user1.display())
user2=users("jayanth")
print(user2.display())
print(user2.name)
user2.name="jayanth raju" #here we are modifying the attribute
print(user2.display())
user1.age=22 #here age is used in runtime
print(user1.age)
user2.place="vizag" #here place is also used
print(user2.place)
print(user1.__dict__)
print(user2.__dict__)

class users:
    """public attributes usage"""
    def __init__(self,name):
        self.name="vardhan" #default name for any object
    def display(self):
        return f'{self.name} is a student of pfs-vsp-007 batch'
st1=users("karthik")
print(st1.display())
print(st1.name)
st2=users("jayanth")
print(st2.display())
st2.name="jayanth" #here we are modifying the name
print(st2.display())
'''

#usage of protected attrbutes --> we use single leading underscore. it is just signaled or intended only for internal use within the
#class and its subclasses....
'''
class users:
    """users class with protected attributes"""
    def __init__(self,name,_otp):
        self.name=name #public attribute
        self._otp=_otp #protected attribute
    #instance method
    def display(self):
        print(f'{self.name} is in pfs-vsp-007 batch is lazy sometimes')
        print(f'otp to get access is {self._otp}')
user1=users("vardhan",123456)
print(user1.name,user1._otp)
user1.display()
#we can also modify the protected attributes
user1._otp=35123
user1.display()
'''
#private attributes --> we use special notation as doubleleading underscore such as __password --> accessible only inside the class
#and cannot be directly modified
'''
class codegnanportal:
    """codegnan portal with users data"""
    def __init__(self,username,_otp,__password):
        self.user=username #public attribute
        self._otp=_otp #protected attribute
        self.__password=__password #private attribute
    #to access student setails
    def display(self):
        print(f'student username is {self.user}')
        print(f'student has received otp as {self._otp}')
u1=codegnanportal("vardhan",2415,"vardhan123")
#print(u1.user,u1._otp,u1.__password)
print(u1.__dict__)
print(u1._codegnanportal__password) #here password can be called using namemangling --> here it is stored with classname as specialcase...
u1.display()
'''
#in above case we prefer namemangling but the right way usage of accessors and modifiers in python (getter() and setter() methods)

class codegnanportal:
    """codegnan portal with users data"""
    def __init__(self,username,_otp,__password):
        self.user=username #public attribute
        self._otp=_otp #protected attribute
        self.__password=__password #private attribute
    #usage of getter() method
    def get_password(self):
        #return "******"
        return self.__password
    #to modify the private attribute we use setter() method
    def set_password(self,new_password):
        if len(new_password) <=6:
            print("password criteria not matched,enter more than 6 characters")
        else:
            self.__password=new_password
            print("now password is updated")
u1=codegnanportal("vardh",1423,"vardhan123")
print(u1.get_password())
u1.set_password("vardh") #as it is not greateer than 6 it not allowed
print(u1.get_password())
u1.set_password("vardhan@123")
print(u1.get_password())
print(u1.__dict__)


