# ==========================================
# DESARROLLO DE FUNCIONES RECURSIVAS
# ==========================================

def convertir_a_binario(numero):
    if numero < 0:
        return "-" + convertir_a_binario(-numero)
    if numero < 2:
        return str(numero)
    return convertir_a_binario(numero // 2) + str(numero % 2)


def contar_digitos(numero):
    numero = abs(numero)
    if numero < 10:
        return 1
    return 1 + contar_digitos(numero // 10)


def calcular_raiz_cuadrada(numero, candidato=0):
    if candidato * candidato > numero:
        return candidato - 1
    return calcular_raiz_cuadrada(numero, candidato + 1)


def raiz_cuadrada_entera(numero):
    if numero < 0:
        return "No existe raíz cuadrada real para números negativos"
    return calcular_raiz_cuadrada(numero)


def convertir_a_decimal(romano):
    valores = {
        'I': 1, 'V': 5, 'X': 10,
        'L': 50, 'C': 100,
        'D': 500, 'M': 1000
    }

    if len(romano) == 0:
        return 0
    if len(romano) == 1:
        return valores[romano]

    if valores[romano[0]] < valores[romano[1]]:
        return valores[romano[1]] - valores[romano[0]] + convertir_a_decimal(romano[2:])
    else:
        return valores[romano[0]] + convertir_a_decimal(romano[1:])


def suma_numeros_enteros(numero):
    if numero == 0:
        return 0
    return numero + suma_numeros_enteros(numero - 1)


def mostrar_menu():
    print("\n===== MENÚ RECURSIVIDAD =====")
    print("1. Convertir a Binario")
    print("2. Contar Dígitos")
    print("3. Raíz Cuadrada Entera")
    print("4. Convertir a Decimal desde Romano")
    print("5. Suma de Números Enteros")
    print("6. Salir")


def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            numero = int(input("Ingrese un número entero: "))
            print("Binario:", convertir_a_binario(numero))

        elif opcion == "2":
            numero = int(input("Ingrese un número entero: "))
            print("Cantidad de dígitos:", contar_digitos(numero))

        elif opcion == "3":
            numero = int(input("Ingrese un número entero: "))
            print("Raíz cuadrada entera:", raiz_cuadrada_entera(numero))

        elif opcion == "4":
            romano = input("Ingrese un número romano (en mayúsculas): ")
            print("Equivalente decimal:", convertir_a_decimal(romano))

        elif opcion == "5":
            numero = int(input("Ingrese un número entero positivo: "))
            print("Suma total:", suma_numeros_enteros(numero))

        elif opcion == "6":
            print("Saliendo del programa...")
            break

        else:
            print("Opción inválida, intente nuevamente.")


if __name__ == "__main__":
    main()
