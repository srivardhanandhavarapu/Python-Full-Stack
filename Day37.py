'''
encapsulation,inheritance,polymorphism
Abstraction -->it is the process of hiding unnecessary and only showing required details.... it is mainly used in
modules by taking help of built-in module --> abc module --> ABC class
it seperates what an object does from how it does, making large codebases easier to understand, maintain and scale...
'''

#now let us take a scenario of instagram --> upload photo, video, make reel....
#itensuresall types follow same structure
'''
import abc
#print(dir(abc))
from abc import ABC,abstractmethod
class content(ABC):  #ABC -->marks the class as an abstract class
    @abstractmethod  #makes the method cumpulsory for all child classes
    def upload(self):
        pass
class photo(content):
    #pass # it raises type error...
    def upload(self):
        print(f'photo is uploading')
        print(f'compressing photo')
        print(f'uploaded photo with captions')
class video(content):
    def upload(self):
        print(f'video is uploaded')
        print(f'encoding the video')
        print(f'video is compressed without losing quality and uploaded')
    #pass
contents=[photo(),video()]
for content in contents:
    content.upload()
    '''

#payment scenario
from abc import ABC,abstractmethod
class paymentprocessor(ABC):
    @abstractmethod
    def pay(self,amount):
        pass #subclass must define different payment option
    def receipt(self,amount):
        #concrete method shared by all subclasses
        print(f'processed payment of {amount}')

class upipayment(paymentprocessor):
    def pay(self,amount):
        print(f'connecting to UPI gateway for {amount}...')
        self.receipt(amount)
class cardpayment(paymentprocessor):
    def pay(self,amount):
        print(f'aurthorizing card for {amount}')
        self.receipt(amount)
upi=upipayment()
upi.pay(1000)
card=cardpayment()
card.pay(500)

#Abstraction --> hides implementation functionally and showws only relevand what the object does
#encapsulation --> bundles the data and methods together while restricting direct access...
#--> how the data is protected...
