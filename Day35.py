#Inheritance--->

'''
It is one of the key features of OOP. It allows the properties of occupation from one class to another.
base class (Parent class) and Derived class(Child Class).

Inheritance Promotes--> Code Reusability, Maintainbility, Batter Organization...

Syntax:-
class BaseClass:
    ................
    statements(s)...

class DerivedClass((BaseClass):
    ................
    statement(s)..
'''

#Scenario of user name updating in the portal...
'''
class Users:
    """User details"""
    def __init__(self,fname,lname):
        self.fname=fname
        self.lname=lname
    def Full_Name(self):
        return self.fname+self.lname

user1=Users("andhavarapu","srivardhan")
print(user1.FullName())

#Updateing using Base class

class UpdateUsers(Users):
    def Update_name(self):
        return self.fname.title().strip()+" "+self.lname.title().strip()

user2=UpdateUsers("andhavarapu","srivardhan")
print(user2.Full_Name()) #base class method
#print(dir(user2))
print(user2.Update_name()) #child class method
'''
#single inheritance --> it occurs when one child class inherits the properties from one parent class --> fingerprint
'''
class parent:
    pass
class child(parent):
    pass
'''

#banking scenario
'''
class RBI:
    """parent class with major cash holding"""
    available_cash=10000000 #class attribute
    @classmethod
    def rbi_cash(cls):
        print(f'RBI has {cls.available_cash}')
class SBI(RBI):
    pass
class HDFC(RBI):
    hdfc_cash=5000000
    @classmethod
    def hd_cash(cls):
        print(f'HDFC cash is {cls.hdfc_cash}')
        print(f'total cash is {cls.hdfc_cash+cls.available_cash}')
#sbi_acc=sbi()
#print(dir(sbi_acc))
#print(sb_acc.available_cash)
#sbi_acc.rbi_cash()
hdfc=HDFC()
hdfc.hd_cash()
hdfc.rbi_cash()
'''
'''
class RBI:
    """parent class with major cash holding"""
    cash=10000000 #class attribute
    @classmethod
    def rbi_cash(cls):
        print(f'RBI has {RBI.cash}')
class SBI(RBI):
    pass
class HDFC(RBI):
    cash=5000000
    @classmethod
    def hd_cash(cls):
        print(f'HDFC cash is {cls.cash}')
        #print(f'total cash is {cls.cash+cls.cash}')
        print(f'total cash is {cls.cash+RBI.cash}')
#sbi_acc=sbi()
#print(dir(sbi_acc))
#print(sb_acc.available_cash)
#sbi_acc.rbi_cash()
hdfc=HDFC()
hdfc.hd_cash()
hdfc.rbi_cash()
'''

#now let us implement the same using constructor
#kid --> father scenario
'''
class father:
    """father class will have some property value"""
    def __init__(self):
        self.property=5000000
    def father_property(self):
        print(f'father property is {self.property}')
class kid(father):
    pass
k=kid()
print(k.property)
k.father_property()
'''
#now we extend same example
'''
class father:
    """father class will have some property value"""
    def __init__(self):
        self.property=5000000
    def father_property(self):
        print(f'father property is {self.property}')
class kid(father):
    def __init__(self):
        self.property=100000
    def kid_property(self):
        print(f'kid own property is {self.property}')
        #print(f'kid final property is {self.property+self.property}')
        print(f'kid final property is {self.property+father.property}')
k=kid()
k.kid_property()
k.father_property() # constructor overriding is happening
'''
#in the above parent class constructor is overridden so now we have the usage of super()--> constructor overriding
#-->super().__init__() --> calls superclass constructor
#-->super().__init__(args)--> calls superclass constructor with args
#-->super().method--> calls superclass method
class father:
    """father class will have some property value"""
    def __init__(self):
        self.fproperty=5000000
    def father_property(self):
        print(f'father property is {self.fproperty}')
class kid(father):
    def __init__(self):
        super().__init__() #calls supzerclass constructor
        self.kproperty=100000
    def kid_property(self):
        print(f'kid own property is {self.kproperty}')
        print(f'kid final property is {self.kproperty+self.fproperty}')
d=kid()
print(d.fproperty)
print(d.kproperty)
d.kid_property()
d.father_property()

