from abc import ABC, abstractmethod

class phonepay(ABC):
    def input(self):
        print("scan QR/ mobile number you needd to give")
    def amount(self):
        print("enter the amount")
    def pin(self):
        print("enter the UPIpin")

    @abstractmethod
    def transaction(self):
        pass
    def status(self):
        print("paymenent status")


class HDFC(phonepay):
    def transaction(self):
        print("Transaction through HDFC")

class SBI(phonepay):
    def transaction(self):
        print("Transaction through SBI")

class UNION(phonepay):
    def transaction(self):
        print("Transaction through UNION")    

User1 = HDFC
User1.input()
User1.amount()
User1.pin()
User1.transaction()
User1.status()



User2 = SBI
User2.input()
User2.amount()
User2.pin()
User2.transaction()
User2   .status()

User3 = UNION
User3.input()
User3.amount()
User3.pin()
User3.transaction()
User3.status()

