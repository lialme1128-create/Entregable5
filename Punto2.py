#Determinar si es par o impar
numero=int(input("Ingrese un número: "))
if numero %2==0:
    print("El número es par")
else:
    print("El número es impar")
#Bucle for 
numeros=[1,2,3,4,5]
print("Cuadrados de los números: ")
for n in numeros:
    print(f"El cuadrado de {n} es {n**2}")
#Bucle while 
entrada=""
while entrada !="salir":
    entrada=input("Escribe algo (o salir para terminar): ")
    print("Escribistes: ",entrada)