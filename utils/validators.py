def validar_opcion(mensaje, minimo, maximo):
    while True:
        try:
            opcion = int(input(mensaje))

            if minimo <= opcion <= maximo:
                return opcion

            print(f"Seleccione una opción entre {minimo} y {maximo}.")

        except ValueError:
            print("Error: debe ingresar un número entero.")


def validar_texto(mensaje):
    while True:
        texto = input(mensaje).strip()

        if texto:
            return texto

        print("Error: este campo no puede estar vacío.")


def validar_numero(mensaje):
    while True:
        try:
            numero = float(input(mensaje))

            if numero >= 0:
                return numero

            print("Error: el número no puede ser negativo.")

        except ValueError:
            print("Error: debe ingresar un valor numérico.")


def validar_confirmacion(mensaje):
    while True:
        respuesta = input(mensaje).strip().upper()

        if respuesta in ("S", "N"):
            return respuesta == "S"

        print("Ingrese S para sí o N para no.")


def validar_documento(mensaje):
    while True:
        documento = input(mensaje).strip()

        if documento.isdigit():
            return documento

        print("Error: el documento solo debe contener números.")


def validar_correo(mensaje):
    while True:
        correo = input(mensaje).strip()

        if "@" in correo and "." in correo.split("@")[-1]:
            return correo

        print("Error: ingrese un correo electrónico válido.")