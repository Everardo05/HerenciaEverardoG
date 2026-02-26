class Persona(object):
    
    def __init__(self):
        self.nombre=""
        self.apellidos=""
        
    def leerDatosPersona(self):
        self.nombre = input("Nombre:  ")
        self.apellidos = input("Apellidos:  ")
        
    def MostrarDatosPersona(self):
        print(self.nombre, self.apellidos)
        
        
