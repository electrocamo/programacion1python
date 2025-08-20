from calculadora.calculos import promedio, mediana, moda, desviacion_estandar

def main():
    data = [1.1, 3.0, 5.6, 8.0, 12.4, 4.0, 3.2, 5.2]

    print("Promedio:", promedio(data))
    print("Mediana:", mediana(data))
    print("Moda:", moda(data))
    print("Desviación estándar:", desviacion_estandar(data))

