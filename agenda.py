import json
from pathlib import Path

RUTA_AGENDA = Path(__file__).parent / "agenda.json"



def cargar_agenda():                           # NUEVO
    try:
        with open("agenda.json", "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return {}


def guardar_agenda(agenda):                    # NUEVO
    with open("agenda.json", "w", encoding="utf-8") as archivo:
        json.dump(agenda, archivo, ensure_ascii=False, indent=4)

def pedir_dato(mensaje):
    while True:
        dato = input(mensaje).strip()
        if not dato:
            print("Este campo no puede quedar vacío. Inténtalo de nuevo.")
        else:
            return dato


def agregar_contacto(agenda):
    nombre = pedir_dato("Ingrese el nombre del contacto: ").lower()

    if nombre in agenda:
        print(f"{nombre.title()} ya existe con el teléfono {agenda[nombre]}.")
        confirmar = input("¿Quieres actualizar el teléfono? (si/no): ")
        if confirmar.lower() in ["si", "s", "sí"]:
            nuevo_telefono = pedir_dato("Ingrese el nuevo teléfono: ")
            agenda[nombre] = nuevo_telefono
            guardar_agenda(agenda)             # NUEVO
            print("Teléfono actualizado exitosamente.")
        else:
            print("Teléfono no actualizado.")
    else:
        telefono = pedir_dato("Ingrese el teléfono del contacto: ")
        agenda[nombre] = telefono
        guardar_agenda(agenda)                 # NUEVO
        print("Contacto agregado exitosamente.")


def buscar_contacto(agenda):
    nombre = input("Ingrese el nombre del contacto a buscar: ").lower()
    if nombre in agenda:
        print(f"Teléfono de {nombre.title()}: {agenda[nombre]}")
    else:
        print("Contacto no encontrado.")


def ver_contactos(agenda):
    if not agenda:
        print("No hay contactos en la agenda.")
    else:
        print("Lista de contactos:")
        for nombre, telefono in agenda.items():
            print(f"Nombre: {nombre.title()}, Teléfono: {telefono}")


def eliminar_contacto(agenda):
    nombre = input("Ingrese el nombre del contacto a eliminar: ").lower()
    if nombre in agenda:
        confirmar = input("¿Está seguro de que desea eliminar este contacto? (si/no): ")
        if confirmar.lower() in ["si", "s", "sí"]:
            del agenda[nombre]
            guardar_agenda(agenda)             # NUEVO
            print("Contacto eliminado exitosamente.")
        else:
            print("Eliminación cancelada.")
    else:
        print("Contacto no encontrado.")


agenda = cargar_agenda()                       # CAMBIÓ (antes: agenda = {})

while True:
    print("\n1. Agregar  2. Buscar  3. Ver contactos  4. Eliminar  5. Salir")
    opcion = input("Ingrese una opción: ")
    if opcion == "1":
        agregar_contacto(agenda)
    elif opcion == "2":
        buscar_contacto(agenda)
    elif opcion == "3":
        ver_contactos(agenda)
    elif opcion == "4":
        eliminar_contacto(agenda)
    elif opcion == "5":
        print("Saliendo del programa.")
        break
    else:
        print("Opción inválida. Por favor, ingrese una opción válida.")