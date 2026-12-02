# Alfabeto morse basado en https://es.wikipedia.org/wiki/Código_morse
TEXTO_A_MORSE: dict[str, str] = {
    "A": ".—",
    "B": "—...",
    "C": "—.—.",
    "CH": "————",
    "D": "—..",
    "E": ".",
    "F": "..—.",
    "G": "——.",
    "H": "....",
    "I": "..",
    "J": ".———",
    "K": "—.—",
    "L": ".—..",
    "M": "——",
    "N": "—.",
    "Ñ": "——.—",
    "O": "———",
    "P": ".——.",
    "Q": "——.—",
    "R": ".—.",
    "S": "...",
    "T": "—",
    "U": "..—",
    "Ü": "..——",
    "V": "...—",
    "W": ".——",
    "X": "—..—",
    "Y": "—.——",
    "Z": "——..",
    "0": "—————",
    "1": ".————",
    "2": "..———",
    "3": "...——",
    "4": "....—",
    "5": ".....",
    "6": "—....",
    "7": "——...",
    "8": "———..",
    "9": "————.",
    ".": ".—.—.—",
    ",": "——..——",
    "?": "..——..",
    '"': ".—..—.",
    "/": "—..—.",
}

# Diccionario inverso para traducir de morse a texto
MORSE_A_TEXTO: dict[str, str] = {codigo: signo for signo, codigo in TEXTO_A_MORSE.items()}


def es_morse(entrada: str) -> bool:
#Detecta automáticamente si la cadena corresponde a código morse.
    contenido = entrada.strip()
    if not contenido:
        return False

    # Si contiene caracteres distintos de '.', '—' y espacios, se trata como texto natural
    for caracter in contenido:
        if caracter not in (".", "—", " "):
            return False

    return True


def texto_a_morse(texto: str) -> str:
#Convierte texto natural a código morse usando ' ' entre símbolos y '  ' entre palabras.
    texto_mayus = texto.upper()
    palabras = texto_mayus.split()
    palabras_morse: list[str] = []

    for palabra in palabras:
        simbolos: list[str] = []
        i = 0

        while i < len(palabra):
            # Comprobamos primero si hay un dígrafo "CH" (en mayúsculas tras .upper())
            if i + 1 < len(palabra) and palabra[i : i + 2] == "CH":
                simbolos.append(TEXTO_A_MORSE["CH"])
                i += 2
            else:
                caracter = palabra[i]
                if caracter in TEXTO_A_MORSE:
                    simbolos.append(TEXTO_A_MORSE[caracter])
                i += 1

        if simbolos:
            # Unimos cada letra o signo de la palabra con un único espacio
            palabras_morse.append(" ".join(simbolos))

    # Separamos las palabras con dos espacios
    return "  ".join(palabras_morse)


def morse_a_texto(morse: str) -> str:
#Convierte código morse a texto natural.
    # Dividimos las palabras por dos espacios
    palabras_morse = morse.strip().split("  ")
    palabras_texto: list[str] = []

    for palabra in palabras_morse:
        if not palabra:
            continue
        # Cada símbolo o letra dentro de una palabra está separado por un espacio
        codigos = palabra.split(" ")
        letras = [MORSE_A_TEXTO.get(codigo, "?") for codigo in codigos if codigo]
        palabras_texto.append("".join(letras))

    return " ".join(palabras_texto)


def traducir_morse_texto(entrada: str) -> str:
#Detecta el formato de entrada y devuelve la traducción correspondiente.
    if es_morse(entrada):
        return morse_a_texto(entrada)
    return texto_a_morse(entrada)


if __name__ == "__main__":
    ejemplo_texto = "Walter Arias del Grupo K015"
    morse_generado = traducir_morse_texto(ejemplo_texto)
    texto_recuperado = traducir_morse_texto(morse_generado)

    print("Texto original:   ", ejemplo_texto)
    print("A código morse:   ", morse_generado)
    print("De vuelta a texto:", texto_recuperado)