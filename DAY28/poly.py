'''
class hotstar:
    def __init__(self):
        print("Welcome to Hotstar".center(50,"*"))
    def login(self):
        print("you can login to hotstar")

    def search(self):
        print("you can search your favourite shows")
    def history(self):
        print("you can see your history")
    def setting(self):
        print("you can change your settings")
    def grid(self):
        print("dashboard grid")
    def quality(self):
        print("quality will be low")
    def video(self):
        print("you only have limited access to videos")
    def device(self):
        print("you can use only 1 device")

class Premiumhotstar(hotstar):
    def __init__(self):
        print("Welcome to Hotstar".center(50,"*"))
    def login(self):
        print("you can login to hotstar")
    def search(self):
         print("you can search your favourite shows")
    def history(self):
            print("you can see your history")
    def setting(self):
        print("you can change your settings")
    def grid(self):
        print("dashboard grid")
    def quality(self):
        print("quality will be low")
    def video(self):
        print("you only have limited access to videos")
    def device(self):
        print("you can use only 1 device")


user1=hotstar()
user1.login()
user1.history()
user1.setting()
user1.grid()
user1.quality()
user1.video()
user1.device()

user2=Premiumhotstar()
user2=hotstar()
user2.login()
user2.history()
user2.setting()
user2.grid()
user2.quality()
user2.video()
user2.device()
'''
#operator overloading
class number:
    def __init__(self,n):
        self.n= n
    def __add__(self,other):
        return self.n + other.n
    def __sub__(self,other):
        return self.n - other.n
    def __mul__(self,other):
        return self.n + other.n
    def __truediv__(self,other):
        return self.n / other.n
    def __lt__(self,other):
        return self.n < other.n
    def __gt__(self,other):
        return self.n > other.n
    def __eq__(self,other):
        return self.n == other.n    
    def __ne__(self,other):
        return self.n!= other.n
    def __str__(self):
        return str(self.n)     


n1=number(10)
n2=number(20)

print(n1+n2)
print(n1-n2)
print(n1*n2)
print(n1/n2)
print(n1<n2)
print(n1>n2)
print(n1<n2)
print(n1==n2)
print(n1!=n2)
