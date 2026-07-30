import os

# Aquí escribes el nombre del archivo que tú creaste manualmente
archivo = input("Nombre del archivo existente (ejemplo: registros.txt): ").strip()


def verificar_archivo():
    if not os.path.exists(archivo):
        print("\n❌ El archivo no existe.")
        print("Crea el archivo manualmente y vuelve a ejecutar el programa.")
        return False
    return True


def guardar_registro():
    if not verificar_archivo():
        return

    print("\n NUEVO REGISTRO ")

    nombre = input("Nombre: ").strip()
    matricula = input("Matrícula: ").strip()
    correo = input("Correo: ").strip()
    telefono = input("Teléfono: ").strip()

    if nombre == "" or matricula == "" or correo == "" or telefono == "":
        print("\n❌ Todos los campos son obligatorios.")
        return

    with open(archivo, "a", encoding="utf-8") as f:
        f.write("NOMBRE: " + nombre + "\n")
        f.write("MATRÍCULA: " + matricula + "\n")
        f.write("CORREO: " + correo + "\n")
        f.write("TELÉFONO: " + telefono + "\n")
        f.write("-" * 30 + "\n")

    print("\n✅ Registro guardado correctamente.")


def leer_archivo():
    if not verificar_archivo():
        return

    with open(archivo, "r", encoding="utf-8") as f:
        contenido = f.read()

    print("\n===== CONTENIDO DEL ARCHIVO =====")

    if contenido == "":
        print("⚠ El archivo está vacío.")
    else:
        print(contenido)


def actualizar_nombre():
    if not verificar_archivo():
        return

    nombre_actual = input("\nNombre que desea cambiar: ").strip()
    nombre_nuevo = input("Nuevo nombre: ").strip()

    with open(archivo, "r", encoding="utf-8") as f:
        contenido = f.read()

    buscar = "NOMBRE: " + nombre_actual
    reemplazar = "NOMBRE: " + nombre_nuevo

    if buscar not in contenido:
        print("\n❌ Nombre no encontrado.")
        return

    contenido = contenido.replace(buscar, reemplazar)

    with open(archivo, "w", encoding="utf-8") as f:
        f.write(contenido)

    print("\n✅ Nombre actualizado correctamente.")


def menu():

    while True:
        print("""

      MENÚ PRINCIPAL


1. Guardar registro
2. Leer archivo
3. Actualizar nombre
4. Salir

""")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            guardar_registro()

        elif opcion == "2":
            leer_archivo()

        elif opcion == "3":
            actualizar_nombre()

        elif opcion == "4":
            print("\n✅ Programa finalizado.")
            break

        else:
            print("\n❌ Opción inválida.")


menu()