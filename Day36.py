'''
Polymorphism --> poly means many,morph --> forms

method overloading , method overriding, operator overloading..
'''

#hotstar --> free user,premium user,vip user
'''
class hotstar:
    """basic example to  understand polymorphism"""
    def watch(self):
        print(f'welcome to hotstar home page......content loading')
    def watch(self,movie):
        self.movie=movie
        print(f'loaded hotstar and watching {self.movie}')
user=hotstar()
user.watch("vardhan")
'''
#now we extend above method overloading case with default arguments
'''
class hotstar:
    """mol with default arguments"""
    def watch(self,movie=None):
        self.movie=movie
        if self.movie==None:
            print(f'welcome to hotstar home page......content loading')
        else:
            print(f'watching {self.movie}')
user1=hotstar()
user1.watch()
user1.watch("vardhan")
'''
#method overloading with variable length arguments usage
'''
class hotstar:
    """mol with *args usage"""
    def add_to_watchlist(self,*movies):
        print(f'movies added.....')
        for movie in movies:
            print(f'user watching {movie}')
user=hotstar()
user.add_to_watchlist("leo","vikram","raajasaab","itlu arjuna")
'''
#method overloading with type of arguments usage
'''
class hotstar:
    """cheking the type of arguments usage"""
    def movies_list(self,content):
        if isinstance(content,str):
            print(f'watching {content}')
        elif isinstance(content,list):
            print(f'movies added')
            for movies in content:
                print(movies)
u1=hotstar()
u1.movies_list("vikram")
data=["leo","vikram","raajasaab","itlu arjuna"]
u1.movies_list(data)
'''
#above cases -->method overloading (compile time polymorphism)

#method overriding --> inheritance case(as when child class and parent class posses the same method name where we only want the behaviour
#change for both parent and child cases)

#different subscription plans in hotstar
'''
class free_user:
    """method overriding with hotstar scenario of different subscription plan"""
    def watch(self):
        print(f'watching free content with advertisements')

class VIP_user(free_user):
    def watch(self):
        print(f'watching premium content without advertisements')

class premium_user(free_user):
    def watch(self):
        print(f'watching live content and premium movies')
u1=free_user()
#u1.watch()
u2=VIP_user()
#u2.watch()
u3=premium_user()
u3.watch()
'''
#different objects with same method exhibiting different behaviour if you want to access parent class method also instead of overriding
#super
'''
class free_user:
    """method overriding with hotstar scenario of different subscription plan"""
    def watch(self):
        print(f'watching free content with advertisements')

class VIP_user(free_user):
    def watch(self):
        super().watch()
        print(f'watching premium content without advertisements')

class premium_user(free_user):
    def watch(self):
        super().watch()
        print(f'watching live content and premium movies')
u1=free_user()
#u1.watch()
u2=VIP_user()
#u2.watch()
u3=premium_user()
u3.watch()
'''
#if you can transform the above hierarchial to multilevel premium user get all access.....
#operator overloading --> +,-,*,/
#magic methods/dunder methods
'''
a=15;b=25
print(a+b)
print(a.__add__(35))
print("codegnan"+"python")
print("codegnan".__add__("python"))

a="codegnan is in vizag"
print(a)
print(a.__str__()) #it just returns same as above output

a=[1,2,3,4];b=[3,4,5]
print(a+b) #merging
print(a.__add__(b))
'''

class watchhistory:
    """watch history"""
    def __init__(self,hours):
        self.hours=hours
    def __add__(self,other):
        return self.hours+other.hours
    def new(self):
        return f'watching content for {self.hours} hours'
#u1=watchhistory(100)
#u2=watchhistory(50)
#print(u1+u2) #typeerror
#print(u1.hours+u2.hours)
u1=watchhistory(100)
u2=watchhistory(50)
print(u1+u2)
print(u1.new(),u2.new())
