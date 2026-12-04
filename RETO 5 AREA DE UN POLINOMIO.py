# Programa para calcular el area de diferentes poligonos
# Se utiliza una sola funcion para calcular el triangulo,
# el cuadrado y el rectangulo
def calcular_area(tipo, medida1, medida2=0):

    # Calculamos el area del triangulo
    if tipo.lower() == "triangulo":
        area = (medida1 * medida2) / 2
        return area

    # Calculamos el area del cuadrado
    elif tipo.lower() == "cuadrado":
        area = medida1 * medida1
        return area

    # Calculamos el area del rectangulo
    elif tipo.lower() == "rectangulo":
        area = medida1 * medida2
        return area

    # Si el poligono no esta entre los permitidos
    else:
        return "Poligono no soportado"


# Calculamos el area de un triangulo
area_triangulo = calcular_area("triangulo", 10, 5)
print("Area del triangulo:", area_triangulo)

# Calculamos el area de un cuadrado
area_cuadrado = calcular_area("cuadrado", 4)
print("Area del cuadrado:", area_cuadrado)

# Calculamos el area de un rectangulo
area_rectangulo = calcular_area("rectangulo", 8, 6)
print("Area del rectangulo:", area_rectangulo)