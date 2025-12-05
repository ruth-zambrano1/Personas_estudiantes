class persona:
    def __init__(self, nombre):
        self.nombre= nombre
        
    def bañarse(self):
        print(f"se esta bañando {self.nombre}")

    def alimentarse (self):
        print (f"esta desayunando {self.nombre}")
    
    def tomar_autobus (self):
        print(f"esta tomando el autobus {self.nombre}")
        
        

persona1= persona('Sofia')
persona2= persona('laura')
perosna3= persona('Ana')

persona1.bañarse()
persona2.alimentarse()
perosna3.tomar_autobus()