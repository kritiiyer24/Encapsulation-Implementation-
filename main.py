# Write a program to create a class 
# Computer with a private attribute 
# max_price and methods sell(to display) 
# the selling price and setmaxprice(change 
# the private attribute max_price). Now create 
# an object for the class Computer. Try changing 
# the value of max price and use the sell function 
# to display
# the updated price. Use a setter function to update the value and again display the price.

class Computer:
    def __init__(self,max_price):
        self.__max_price=max_price 
    def sell(self):
        print("Max price is", self.__max_price)
    def setMaxPrice(self,max_price):
        self.__max_price=max_price

a=Computer(1100)
a.sell()
a.__max_price=1200
a.sell()
a.setMaxPrice(1300)
a.sell()
