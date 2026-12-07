# Generador seguro de contraseñas - versión 0.1
# [No visto en clase] Los comentarios con # explican el código.

LONGITUD_MIN = 15
LONGITUD_MAX = 64
MINUSCULAS = "abcdefghijklmnopqrstuvwxyz"
MAYUSCULAS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
NUMEROS = "0123456789"
SIMBOLOS = "!@#$%&*()-_=+[]{};:,.?"


# Solicita una respuesta válida y devuelve True o False.
def preguntar_si_no(mensaje):
    while True:
        # [No visto en clase] strip() elimina espacios y lower() convierte a minúsculas.
        respuesta = input(mensaje).strip().lower()
        if respuesta == "s":
            return True
        elif respuesta == "n":
            return False
        else:
            print("Error: responde s o n.")


# Solicita una longitud entera dentro del rango permitido.
def pedir_longitud():
    while True:
        # [No visto en clase] strip() elimina espacios alrededor del texto.
        texto = input("Longitud deseada (15-64): ").strip()
        # [No visto en clase] isdecimal() comprueba que el texto contiene dígitos decimales.
        if not texto.isdecimal():
            print("Error: escribe un número entero sin signo.")
        else:
            # [No visto en clase] try/except evita fallos de conversión (por ejemplo, textos enormes).
            try:
                longitud = int(texto)
            except ValueError:
                print("Error: escribe un número entero entre 15 y 64.")
                continue
            if longitud >= LONGITUD_MIN and longitud <= LONGITUD_MAX:
                return longitud
            else:
                print("Error: la longitud debe estar entre 15 y 64.")


# Construye una lista de los conjuntos seleccionados por el usuario.
def pedir_tipos():
    while True:
        conjuntos = []
        if preguntar_si_no("¿Incluir minúsculas? (s/n): "):
            conjuntos.append(MINUSCULAS)
        if preguntar_si_no("¿Incluir mayúsculas? (s/n): "):
            conjuntos.append(MAYUSCULAS)
        if preguntar_si_no("¿Incluir números? (s/n): "):
            conjuntos.append(NUMEROS)
        if preguntar_si_no("¿Incluir símbolos? (s/n): "):
            conjuntos.append(SIMBOLOS)

        if conjuntos != []:
            return conjuntos
        else:
            print("Error: elige al menos un tipo de carácter.")


# Coordina la configuración y muestra el avance del programa.
def main():
    print("GENERADOR SEGURO DE CONTRASEÑAS")
    print("Versión 0.1 - Configuración inicial")
    longitud = pedir_longitud()
    conjuntos = pedir_tipos()

    print("\nCONFIGURACIÓN SELECCIONADA")
    print("Longitud:", longitud, "caracteres")
    print("Tipos elegidos:")
    for conjunto in conjuntos:
        if conjunto == MINUSCULAS:
            print("- Minúsculas")
        elif conjunto == MAYUSCULAS:
            print("- Mayúsculas")
        elif conjunto == NUMEROS:
            print("- Números")
        else:
            print("- Símbolos")

    print("Configuración validada correctamente.")
    print("Generación de contraseñas: pendiente para la siguiente versión.")
    print("Fin del programa.")


# [No visto en clase] Ejecuta main() solo si se abre este archivo directamente.
if __name__ == "__main__":
    main()
