
    def _init_(self,color):
        self.color=color
        
    def arrancar(self):
        print(f"arrancando el vehiculo de color {self.color}")
        


auto2=Automovil('amarillo')
auto3=Automovil('verde')


auto2.arrancar()
auto3.arrancar()