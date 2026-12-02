'''
#for super model we can use the super() function to call the parent class method from the child class.
class whatsappv1:
    def status(self):
        print("you can upload any images or videos as your status for 24 hours")
class whatsappv2(whatsappv1):
    def status(self):
        super().status()
        print("you can replay and react you the status of your friends")
class whatsappv3(whatsappv2):
    def status(self):
        super().status()
        print("you can like the status of your friends and also you can share the status of your friends")

print("----------user 1----------")
user1=whatsappv1()
user1.status()

print("----------user 2----------")
user2=whatsappv2()
user2.status()

print("----------user 3----------")
user3=whatsappv3()
user3.status()
'''
'''
#in heritance complexity
class whatsappv1:
    def status(self):
        print("you can upload any images or videos as your status for 24 hours")
class whatsappv2:
    def status(self):
        print("you can replay and react you the status of your friends")
class whatsappv3(whatsappv2,whatsappv1):
    def status(self):
        whatsappv1.status(self)
        whatsappv2.status(self)
        print("you can like the status of your friends and also you can share the status of your friends")

print("----------user 1----------")
user1=whatsappv1()
user1.status()

print("----------user 2----------")
user2=whatsappv2()
user2.status()

print("----------user 3----------")
user3=whatsappv3()
user3.status()
'''

class whatsappv1:
    def status(self):
        print("you can upload any images or videos as your status for 24 hours")
class whatsappv2:
    def status(self):
        print("you can replay and react you the status of your friends")
class whatsappv3(whatsappv2,whatsappv1):
    def status(self):
        whatsappv1.status(self)
        whatsappv2.status(self)
        print("you can like the status of your friends and also you can share the status of your friends")

print("----------user 1----------")
user1=whatsappv1()
user1.status()

print("----------user 2----------")
user2=whatsappv2()
user2.status()

print("----------user 3----------")
user3=whatsappv3()
user3.status()