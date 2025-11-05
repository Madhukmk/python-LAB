class Book:
    __price=1250
    def sell(self, price=None):
        print("Selling book at price:",self.__price)
    def set_price(self,x):
        self.__price=x
GOT = Book()
GOT.sell()
GOT.set_price(2500)
GOT.sell()