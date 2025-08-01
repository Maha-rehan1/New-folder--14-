class computer:
    def __init__(self):
        self.__price = 1000
    def setprice(self,sendprice):
        self.__price = sendprice
    def printprice(self):
        print("the value of private variable price is", self.__price)

c1 = computer()
c1.printprice()
c1.__price = 5000
c1.printprice()
c1.setprice(5000)
c1.printprice()