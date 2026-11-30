
def multi():
    mult = int(input("Ingrese el numero de la tabla que quiere (1-10): "))

    if mult > 0 and mult <= 10:
     for val in range(1,11):
        resultado = val * mult
        tipo = "par" if resultado % 2 == 0 else "impar"
        print(f"{mult} x {val} = {resultado} {tipo}")

    else:
        print("Elegiste un numero fuera del rango")