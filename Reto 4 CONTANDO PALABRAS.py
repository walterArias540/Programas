def contar_palabras(texto: str) -> dict[str, int]:
#Cuenta cuántas veces aparece cada palabra ignorando puntuación y mayúsculas/minúsculas.
    conteo: dict[str, int] = {}
    palabra_actual = ""

    for caracter in texto:
        # Convertimos el carácter a minúscula manualmente si es una letra mayúscula ASCII
        codigo = ord(caracter)
        if 65 <= codigo <= 90:
            caracter = chr(codigo + 32)
            codigo += 32

        # Verificamos si el carácter es una letra minúscula ASCII o un dígito
        es_letra_o_digito = (97 <= codigo <= 122) or (48 <= codigo <= 57)

        if es_letra_o_digito:
            palabra_actual += caracter
        else:
            # Si encontramos un separador o signo de puntuación y había una palabra formada, la registramos
            if palabra_actual != "":
                if palabra_actual in conteo:
                    conteo[palabra_actual] = conteo[palabra_actual] + 1
                else:
                    conteo[palabra_actual] = 1
                palabra_actual = ""

    # Si el texto termina justo con una palabra (sin puntuación final), registramos la última
    if palabra_actual != "":
        if palabra_actual in conteo:
            conteo[palabra_actual] = conteo[palabra_actual] + 1
        else:
            conteo[palabra_actual] = 1

    return conteo


def mostrar_recuento(conteo: dict[str, int]) -> None:
    """Muestra el recuento final de cada palabra por consola."""
    for palabra in conteo:
        print(f"{palabra}: {conteo[palabra]}")


if __name__ == "__main__":
    ejemplo = "Este es el cuarto reto para subir a gifthub, y entregarlo para el examen."
    resultado = contar_palabras(ejemplo)
    mostrar_recuento(resultado)