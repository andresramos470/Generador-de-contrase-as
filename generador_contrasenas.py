# Generador seguro de contraseñas - versión 1.0
# Lógica de la programación - UIDE
# [No visto en clase] Los comentarios con # explican el código.

# [No visto en clase] Importación de módulos.
import secrets
import math

# [No visto en clase] La librería de portapapeles es opcional.
try:
    import pyperclip
except ImportError:
    pyperclip = None

# Constantes del programa.
LONGITUD_MIN = 15
LONGITUD_MAX = 64
MINUSCULAS = "abcdefghijklmnopqrstuvwxyz"
MAYUSCULAS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
NUMEROS = "0123456789"
SIMBOLOS = "!@#$%&*()-_=+[]{};:,.?"


# Solicita una respuesta válida de sí o no.
def preguntar_si_no(mensaje):
    while True:
        # [No visto en clase] Elimina espacios y convierte a minúsculas.
        respuesta = input(mensaje).strip().lower()

        if respuesta == "s":
            return True
        elif respuesta == "n":
            return False
        else:
            print("Error: responde s o n.")


# Valida que la longitud sea un entero entre 15 y 64.
def pedir_longitud():
    while True:
        # [No visto en clase] strip() elimina espacios.
        texto = input("Longitud deseada (15-64): ").strip()

        # [No visto en clase] isdecimal() comprueba los dígitos.
        if not texto.isdecimal():
            print("Error: escribe un número entero sin signo.")
        else:
            # [No visto en clase] Controla errores de conversión.
            try:
                longitud = int(texto)
            except ValueError:
                print("Error: escribe un número entero entre 15 y 64.")
                continue

            if longitud < LONGITUD_MIN or longitud > LONGITUD_MAX:
                print("Error: la longitud debe estar entre 15 y 64.")
            else:
                return longitud


# Guarda en una lista los tipos seleccionados.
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


# Genera una contraseña con los tipos y la longitud elegidos.
def generar_contrasena(longitud, conjuntos):
    alfabeto = ""
    caracteres = []

    # Une los conjuntos y garantiza un carácter de cada tipo.
    for conjunto in conjuntos:
        alfabeto = alfabeto + conjunto

        # [No visto en clase] secrets usa aleatoriedad criptográfica.
        caracteres.append(secrets.choice(conjunto))

    # Completa los caracteres restantes con el alfabeto elegido.
    # [No visto en clase] len() cuenta los elementos de la lista.
    for i in range(longitud - len(caracteres)):

        # [No visto en clase] Selección aleatoria segura.
        caracteres.append(secrets.choice(alfabeto))

    # [No visto en clase] Mezcla la lista de forma segura.
    secrets.SystemRandom().shuffle(caracteres)

    # [No visto en clase] join() une la lista en un solo texto.
    return "".join(caracteres)


# Calcula la entropía estimada en bits.
def calcular_entropia(longitud, conjuntos):
    alfabeto = ""

    for conjunto in conjuntos:
        alfabeto = alfabeto + conjunto

    # [No visto en clase] log2() calcula el logaritmo en base 2.
    return longitud * math.log2(len(alfabeto))


# Copia la contraseña si el sistema permite usar el portapapeles.
def copiar_al_portapapeles(texto):

    # [No visto en clase] Controla errores del portapapeles.
    try:
        pyperclip.copy(texto)
        print("Contraseña copiada al portapapeles.")
    except (pyperclip.PyperclipException, OSError):
        print("Aviso: no se pudo acceder al portapapeles.")


# Coordina las funciones y permite repetir la generación.
def main():
    print("GENERADOR SEGURO DE CONTRASEÑAS")
    print("Versión 1.0")

    longitud = pedir_longitud()
    conjuntos = pedir_tipos()
    otra = True

    while otra:
        contrasena = generar_contrasena(longitud, conjuntos)

        print("\nContraseña generada:", contrasena)

        entropia = calcular_entropia(longitud, conjuntos)

        # [No visto en clase] f-string para mostrar un decimal.
        print(f"Entropía estimada: {entropia:.1f} bits")

        if pyperclip is None:
            print("Aviso: la copia no está disponible.")

        elif pyperclip is not None and preguntar_si_no(
                "¿Copiar al portapapeles? (s/n): "):
            copiar_al_portapapeles(contrasena)

        otra = preguntar_si_no(
            "¿Generar otra con la misma configuración? (s/n): ")

    print("Fin del programa.")


# [No visto en clase] Ejecuta main() al abrir directamente el archivo.
if __name__ == "__main__":
    main()
