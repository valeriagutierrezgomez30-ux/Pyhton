def precio():
    peso = int(input("Ingrese el peso del auto en kilogramos: "))
    year = int(input("Ingrese el año del auto: "))

    if year >= 2020:
        year = "reciente"
    elif year >= 2010:
        year = "intermedio"
    else:
        year = "antiguo"

    if peso > 1500:
        peso = "pesado"
    elif peso >= 1000:
        peso = "mediano"
    else:
        peso = "liviano"

    if year == "reciente" and peso == "pesado":
        print("Precio a pagar: 800")

    elif year == "reciente" and peso == "mediano":
        print("Precio a pagar: 650") 

    elif year == "reciente" and peso == "liviano":
        print("Precio a pagar: 500")


    if year == "intermedio" and peso == "pesado":
        print("Precio a pagar: 700")

    elif year == "intermedio" and peso == "mediano":
        print("Precio a pagar: 550")

    elif year == "intermedio" and peso == "liviano":
        print("Precio a pagar: 400")

    if year == "antiguo" and peso == "pesado":
        print("Precio a pagar: 500")

    elif year == "antiguo" and peso == "mediano":
        print("Precio a pagar: 400")

    elif year == "antiguo" and peso == "liviano":
        print("Precio a pagar: 300")