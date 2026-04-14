def sumar(a, b):
    return a + b

# Una prueba simple
if __name__ == "__main__":
    resultado = sumar(2, 3)
    print(f"El resultado es {resultado}")
    if resultado != 6:
        exit(1) # Esto le dice a GitHub: "¡Algo salió mal!"
