# Inicializamos los dos primeros términos de la sucesión de Fibonacci
a, b = 0, 1

# Repetimos el proceso 50 veces para obtener los 50 primeros números
for _ in range(50):
    # Imprimimos el término actual de la sucesión
    print(a)
    # Calculamos el siguiente término sumando los dos anteriores y avanzamos
    a, b = b, a + b