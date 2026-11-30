def compras():
    elex = 0
    while (elex != 4):
        print("1.Patatas") 
        print("2.Melasa")
        print("3.Limon")
        print("4.Salir")

        elex = int(input("Eliga el numero del articulo que desee comprar:  "))
        if (elex == 1):
            print("Elegiste patatas")
        elif (elex == 2):
            print("Elegiste Melasa")
        elif (elex == 3):
            print("Elegiste limon")
        elif (elex == 4):
            print("Saliste de tu compra")
        else: 
            print ("Seleccionaste un numero invalido")
