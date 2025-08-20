def promedio(lista):
    suma = 0
    for item in lista:
        suma += item
    return suma / len(lista)


def mediana(lista):
    lista_ordenada = sorted(lista)
    print(f"La lista ordenada es : {lista_ordenada}")
    n = len(lista_ordenada)

    if n % 2 == 1:
        return lista_ordenada[n // 2]
    else:
        return (lista_ordenada[n // 2 - 1] + lista_ordenada[n // 2]) / 2


def moda(lista):
    frecuencias = {}
    for item in lista:
        frecuencias[item] = frecuencias.get(item, 0) + 1
    
    max_repeticiones = max(frecuencias.values())
    modas = [k for k, v in frecuencias.items() if v == max_repeticiones]

    if len(modas) == 1:
        return modas[0]
    else:
        return modas


def desviacion_estandar(lista):
    mu = promedio(lista)
    varianza = sum((x - mu) ** 2 for x in lista) / len(lista)
    return varianza ** 0.5