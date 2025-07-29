# Paso 1: solicitar entrada al usuario

palabra = input("Por favor, introduce tu edad para verificar que puedas ingresar a la discoteca: ")
# Paso 2: convertir la entrada a un número entero
edad = int(palabra) 
# Paso 3: verificar si la edad es mayor o igual a 18
if edad >= 18:  
    # Paso 4: si la edad es válida, mostrar mensaje de autorización
    print("Puedes ingresar a la discoteca.")                
else:
    # Paso 5: si la edad es menor a 18, mostrar mensaje de denegación
    print("Lo siento, no puedes ingresar a la discoteca.")
# Paso 6: fin del programa

# El programa finaliza aquí, no hay más acciones que realizar.