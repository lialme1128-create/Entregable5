#Lista de nombres de estudiantes
estudiantes=["Ana", "Luis", "Carlos", "Maria"]
print("Lista de estudiantes: ")
for nombre in estudiantes:
    print(nombre)
#Diccionario de informacion de contacto
contacto={
    "nombre": "Juan Perez",
    "correo": "juanperez@gmail.com"
}
print("\nInformación de contacto: ")
for clave,valor in contacto.items():
    print(f"{clave}:{valor}")
#Agregar elementos a esta Lista
opcion=input("\n ¿Quieres agregar a la lista(L) o actualizar el diccionario(D)?")
if opcion.lower()=="l":
    nuevo_estudiante=input("Ingrese el nombre del nuevo estudiante: ")
    estudiantes.append(nuevo_estudiante)
elif opcion.lower()=="d":
    nuevo_correo=input("Ingrese el nuevo correo: ")
    contacto["correo"]=nuevo_correo
    print("Dicionario actualizado: ",contacto)
else:
    print("Opción no valida")