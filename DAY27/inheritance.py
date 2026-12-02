'''
#evelution of whatsapp thing
#multi level inheritance
class WhatsAppv1:
    def message(self):
        print("Sending text message")

class WhatsAppv2(WhatsAppv1):
    def audiocalls(self):
        print("Sending audio call")

class whatrAppv3(WhatsAppv2):
    def videocall(self):
        print("start video call")

print("----------user 1----------")
user1=WhatsAppv1()
user1.message()

print("----------user 2----------")
user2=WhatsAppv2()
user2.message()
user2.audiocalls()

print("-----------user3---------------")
user3=whatrAppv3()
user3.message()
user3.audiocalls()
user3.videocall()
'''
'''
#multiple inheriteance
class WhatsAppv1:
    def message(self):
        print("Sending text message")

class WhatsAppv2(WhatsAppv1):
    def audiocalls(self):
        print("Sending audio call")

class whatrAppv3(WhatsAppv2,WhatsAppv1):
    def videocall(self):
        print("start video call")

print("----------user 1----------")
user1=WhatsAppv1()
user1.message()

print("----------user 2----------")
user2=WhatsAppv2()
user2.audiocalls()

print("-----------user3---------------")
user3=whatrAppv3()
user3.message()
user3.audiocalls()
user3.videocall()
'''
'''

#hi racal inheritance
class whatsappv1:
    def message(self):
        print("Sending text message")
class whatsappv2(whatsappv1):
    def audiocalls(self):
        print("Sending audio call")
class whatsappv3(whatsappv1):
    def videocall(self):
        print("start video call")   

print("----------user 1----------")
user1=whatsappv1()
user1.message()

print("----------user 2----------")
user2=whatsappv2()
user2.message()
user2.audiocalls()

print("----------user 3----------")
user3=whatsappv3()
user3.message()
user3.videocall()
'''
#high breed
class whatsappv1:
    def message(self):
        print("Sending text message")
class whatsappv2(whatsappv1):
    def audiocalls(self):
        print("Sending audio call")
class whatsappv3(whatsappv2):
    def videocall(self):
        print("start video call")   
class whatsappt1:
    def groups(self):
        print("you can create groups")
class whatsappt2():
    def communities(self):
        print("You Can Creat Communities")
class whatsappv4(whatsappt1,whatsappt2,whatsappv3):
    def status(self):
        print("you can update status for 24 hours")


print("----------user 1----------")
user1=whatsappv1()
user1.message()

print("----------user 2----------")
user2=whatsappv2()
user2.message()
user2.audiocalls()

print("----------user 3----------")
user3=whatsappv3()
user3.message()
user3.videocall()

print("----------user 4----------")
user4=whatsappv4()
user4.message()
user4.audiocalls()          
user4.videocall()
user4.groups()
user4.communities()
user4.status()