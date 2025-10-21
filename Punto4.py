#Imprimir un mensaje en consola
print("Calculadora Basica")

#iniciamos el ciclo
while True:
    
    #Solicitamos los números
    a=int(input("Ingresa el primer número: "))
    b=int(input("Ingresa el segundo número: "))
    
    #Mostramos el menú
    print("Selecciona la operación que desea realizar: ")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")
    
    #Pedimos la opción al usuario
    opcion=input("Ingresa el número de la operación (1-4): ")
    
    #Realizamos la operacion segun lo elgido
    if opcion=='1':
        resultado=a+b
        print(f"La suma es: {resultado}")
    elif opcion=='2':
        resultado=a-b
        print(f"La resta es: {resultado}")
    elif opcion=='3':
        resultado=a*b
        print(f"La multiplicación es: {resultado}")
    elif opcion=='4':
        if b!=0:
            resultado=a/b
            print(f"La división es: {resultado}")
        else:
            print(" ⚠️No se puede dividir entre cero(0)!!!")
    else:
        print(" ❌Opción no valida. Intenta nuevamente.")
        
    #Preguntamos al usuario si quiere salir o continuar
    continuar=input("\n¿Deseas realizar otra operación? (s/n): ").lower()
    if continuar!='s':
        print("👋 Gracias por usar la calculadora. ¡Hasta luego!")
        break


#Importamos el módulo para generar números aleatorios
import random  

print("Juego de adivinanza")
print("Adivina el número entre 1 y 50")

#El programa elige un número aleatorio entre 1 y 50
numero_secreto=random.randint(1,50)
#Contador de intentos
intentos=0  
while True:
    intento=int(input("Ingresa tu número: "))
    intentos+=1
    if intento==numero_secreto:
        print(f"🎉 ¡Felicidades! Adivinaste el número {numero_secreto} en {intentos} intentos.")
        break
    elif intento<numero_secreto:
        print("🔼 El número secreto es mayor. Intenta de nuevo.")
    else:
        print("🔽 El número secreto es menor. Intenta de nuevo.")
