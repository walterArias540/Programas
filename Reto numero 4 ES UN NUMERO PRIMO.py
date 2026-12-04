import math

def es_primo(n: int) -> bool:
    """Devuelve True si n es un número primo y False en caso contrario."""
    # Los números menores o iguales a 1 no son primos
    if n <= 1:
        return False
    # El 2 es el único número primo par
    if n == 2:
        return True
    # Cualquier otro número par mayor que 2 no es primo
    if n % 2 == 0:
        return False

    # Solo necesitamos comprobar divisores impares hasta la raíz cuadrada de n
    limite = math.isqrt(n)
    for divisor in range(3, limite + 1, 2):
        if n % divisor == 0:
            return False

    return True


# Recorremos los números del 1 al 100 (ambos incluidos) e imprimimos los primos
for numero in range(1, 101):
    if es_primo(numero):
        print(numero)