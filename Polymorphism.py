class USA():
    def captial(self):
        print("The capital of the USA is Washington DC")
    def language(self):
        print("Englsih is the primary language")
    def type(self):
        print("It is a developed country")
class India():
    def captial(self):
        print("The capital of the Indian is Deli ")
    def language(self):
        print("Hindi is the primary language")
    def type(self):
        print("It is a developed country")
Object1 = USA()
Object2 = India()
for country in (Object1,Object2):
    country.captial()
    country.language()
    country.type()