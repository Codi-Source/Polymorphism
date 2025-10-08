class BMW():
    def Founder(self):
        print("The founders of BMW are Karl Rapp, Gustav Otto, Camillo Castiglioni, and Franz Josef Popp")
    def Created(self):
        print("BMW was founded in 1916")
    def Slogan(self):
        print("BMW's slogan is The Ultimate Driving Machine")
class Ferrari():
    def Founder(self):
        print("The founder of Ferrari is Enzo Ferrari. ")
    def Created(self):
        print("Ferrari was founded in 1947")
    def Slogan(self):
        print("Ferrari's slogan is 'We are the competition'")
Object1 = BMW()
Object2 = Ferrari()
for Car in (Object1,Object2):
    Car.Founder()
    Car.Created()
    Car.Slogan()