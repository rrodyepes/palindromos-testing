r"""
charfun.py
Programa que determina si una cadena proporcionada por el
usuario es palíndroma. Se pregunta por teclado tantas veces
como quiera el usuario hasta que escriba la palabra salir.

Ultima Modificación. 21/11/2024
Autor. Gregorio Coronado Morón
Dependencias. unicodedata
"""
import unicodedata


def esPalindromo(cadena):
    """
    Verifica si una cadena es palíndroma.

    Ignora espacios, puntuación, mayúsculas/minúsculas, tildes y diéresis.
    La 'ñ' se conserva como letra distinta de la 'n'.

    Lanza TypeError si el parámetro no es una cadena de texto.
    Devuelve False si la cadena no contiene ningún carácter alfanumérico.
    """
    if not isinstance(cadena, str):
        raise TypeError("esPalindromo espera una cadena de texto (str)")

    # Protegemos la ñ para que la normalización no la convierta en 'n'
    cadena = cadena.replace("ñ", "\0").replace("Ñ", "\0")

    # Descomponemos (á -> a + tilde) y descartamos las marcas combinadas
    descompuesta = unicodedata.normalize("NFD", cadena)
    sin_marcas = "".join(
        c for c in descompuesta if unicodedata.category(c) != "Mn"
    )

    # Nos quedamos solo con letras/números en minúscula (casefold: ß -> ss)
    limpia = "".join(c.casefold() for c in sin_marcas if c.isalnum() or c == "\0")

    if not limpia:
        return False

    return limpia == limpia[::-1]


def main():
    """Bucle interactivo: pregunta hasta que el usuario escribe 'salir'."""
    while True:
        frase = input("Introduce una frase (o escribe 'salir' para terminar): ")
        if frase.strip().lower() == "salir":
            print("Programa finalizado.")
            break
        if esPalindromo(frase):
            print("La frase es palíndroma.")
        else:
            print("La frase no es palíndroma.")


if __name__ == "__main__":
    main()
