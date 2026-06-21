class Automovil:
    def __init__(self, marca, modelo, velocidad=0):
        self.marca = marca
        self.modelo = modelo
        self.velocidad = velocidad
    def acelerar(self):
        self.velocidad += 10
    def mostrar_informacion(self):
        print(f'Marca: {self.marca}')
        print(f'Modelo: {self.modelo}')
        print(f'Velocidad: {self.velocidad} km/h')

mi_automovil = Automovil('Renault', 'logan')
mi_automovil.acelerar()
mi_automovil.mostrar_informacion()
