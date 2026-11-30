def factoriales():
    n = int(input("Ingresa el numero del que quieres saber el factorial: "))
    if n>25 or n<2:
        print("Numero no valido")
    else:
        factorial = 1
        for i in range(1, n + 1):
            factorial *= i
        print(f"El factorial de {n} es: {factorial}")

factoriales()