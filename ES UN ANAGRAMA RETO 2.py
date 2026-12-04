# Programa para comprobar si dos palabras son anagramas
# Un anagrama se forma cuando dos palabras tienen las mismas letras
# pero están acomodadas en diferente orden

def son_anagramas(palabra1, palabra2):

    # Convertimos las palabras a minusculas
    palabra1 = palabra1.lower()
    palabra2 = palabra2.lower()

    # Comprobamos que las palabras no sean exactamente iguales
    if palabra1 == palabra2:
        return False

    # Ordenamos las letras de cada palabra
    letras1 = sorted(palabra1)
    letras2 = sorted(palabra2)

    # Comparamos las letras para saber si son anagramas
    return letras1 == letras2


# Solicitamos las dos palabras al usuario
palabra1 = input("Ingresa la primera palabra: ")
palabra2 = input("Ingresa la segunda palabra: ")

# Mostramos el resultado de la comparacion
if son_anagramas(palabra1, palabra2):
    print("Verdadero: Las palabras son anagramas")
else:
    print("Falso: Las palabras no son anagramas")