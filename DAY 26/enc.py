'''
class profileStatus:
    def __init__(self):
        self.__foryou = ''
        self._forconnection = ''
        self.foreveryone = ''

    def get_url(self):
        return self.__foryou

    def set_url(self,url):
        self.__foreyou = url

    @property
    def giveaccess(self):
        return self._forconnection

    @giveaccess.setter
    def giveaccess(self,url):
        self._forconnection = url



user = profileStatus()

print("before update:",user.foreveryone)
user.foreveryone = "python.png"
print("after update:",user.foreveryone)

print("before update:",user.get_url)
user.set_url("djwalababu.png")
print("after update:",user.get_url)

print("before update:",user.giveaccess)
user.giveaccess = "maheshbabu.png"
print("after update:",user.giveaccess)

'''

class instagram:
    def __init__(self):
        self.__password = 
        self._post =[]
        self.username = username

    def get_password(self):
        return self.__password
    def set_password(self,newpassword):
        self.__password = newpassword

    @property
    def accesss_post(self):
        return self._post

    @accesss_post.setter
    def access_post(self,newpost):
        self._post.append(newpost)

varshith = instagram("just.varshith","v@144")

print("before update:",varshith.usernmae)
varshith.username = "praveen"
print("after update:",varshith.username)

print("before update:",varshith.newpassword)
varshith.set_url("djwalababu.png")
print("after update:"varshith.newpassword)

print("before update:",varshith.giveaccess)
varshith.giveaccess = "maheshbabu.png"
print("after update:",varshith.newpassword)



