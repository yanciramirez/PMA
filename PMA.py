# Lista para almacenar los números
numeros = []

def mostrar_menu():#funcion del menu
    print("\nMENÚ PRINCIPAL")# imprimir mensaje
    print("1. Ingreso de datos a la lista")# imprimir mensaje
    print("2. Búsqueda de un numero")# imprimir mensaje
    print("3. Eliminación de un numero")# imprimir mensaje
    print("4. Modificación de un numero")# imprimir mensaje
    print("5. Salir del sistema")# imprimir mensaje

def ingresar_datos():# funcion para los datos
    global numeros
    numeros = []
    print("\nIngreso de 5 numeros enteros positivos:")# imprimir mensaje
    while len(numeros) < 5:
        try:
            num = int(input(f"Ingrese el numero #{len(numeros)+1}: "))
            if num > 0:# si es num mayor a 0
                numeros.append(num)
            else:# sino
                print("Solo se permiten numeros positivos.")# imprimir mensaje
        except ValueError:
            print("Intente nuevamente.")# imprimir mensaje
    print("Lista ingresada:", numeros)# imprimir mensaje

def buscar_numero():
    if not numeros:
        print("La lista esta vacia. Ingrese datos primero.")# imprimir mensaje
        return
    try:
        num = int(input("\nIngrese el numero que desea buscar: "))
        if num in numeros:
            indice = numeros.index(num)
            print(f"El numero {num} se encuentra en la posición {indice}.")# imprimir mensaje
        else:
            print(f"El número {num} no se encuentra en la lista.")# imprimir mensaje
        print("Lista actual:", numeros)# imprimir mensaje
    except ValueError:
        print("Entrada no valida.")# imprimir mensaje

def eliminar_numero():
    if not numeros:
        print("La lista esta vacía. Ingrese datos primero.")# imprimir mensaje
        return
    try:
        num = int(input("\nIngrese el numero que desea eliminar: "))
        if num in numeros:
            indice = numeros.index(num)
            numeros[indice] = None
            print(f"El numero {num} ha sido eliminado (reemplazado por None).")# imprimir mensaje
        else:
            print(f"El numero {num} no existe en la lista.")# imprimir mensaje
        print("Lista actual:", numeros)
    except ValueError:
        print("Entrada no valida.")# imprimir mensaje

def modificar_numero():
    if not numeros:
        print("La lista esta vacía. Ingrese datos primero.")# imprimir mensaje
        return
    try:
        num = int(input("\nIngrese el numero que desea modificar: "))# pedir numero a modificar
        if num in numeros:# si num esta en numeros
            nuevo = int(input("Ingrese el nuevo numero para reemplazarlo: "))# pedir el reemplazo
            indice = numeros.index(num)
            numeros[indice] = nuevo
            print(f"El numero {num} ha sido reemplazado por {nuevo}.")# imprimir mensaje
        else:# sino
            print(f"El numero {num} no existe en la lista.")# imprimir mensaje
        print("Lista actual:", numeros)# imprimir mensaje
    except ValueError:
        print("Entrada no valida.")# imprimir mensaje

def salir():#
    print("\nGracias por usar el sistema. Hasta pronto.")# imprimir mensaje

def main():# funcion para opciones
    while True:# para que siempre se ejecute
        mostrar_menu()
        opcion = input("\nSeleccione una opción (1-5): ")# pedir la opcion
        if opcion == '1': #si opcion es igual a 1
            ingresar_datos()
        elif opcion == '2':#si opcion es igual a 2
            buscar_numero()
        elif opcion == '3':#si opcion es igual a 3
            eliminar_numero()
        elif opcion == '4':#si opcion es igual a 4
            modificar_numero()
        elif opcion == '5':#si opcion es igual a 5
            salir()
            break# romper
        else:# sino 
            print("Opción no valida. Intente nuevamente.")# imprimir mensaje

# Ejecutar el prgrama
main()
