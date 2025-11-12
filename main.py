import random

def generar_contraseña(longitud):
    caracteres = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()"
    password = ""
    for i in range(longitud):
        password += random.choice(caracteres)
    return password

longitud = int(input("Ingrese la longitud de la contraseña: "))
contraseña = generar_contraseña(longitud)
print(f"Contraseña generada: {contraseña}")
