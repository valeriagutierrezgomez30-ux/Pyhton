
def juego():
    print("Jueguen a piedra, papel o tijera")
    jugador1 = input("Jugador uno. Eliga piedra, papel o tijera: ")
    jugador2 = input("Jugador dos. Eliga piedra, papel o tijera: ")

    if jugador1 == jugador2 :
        print("empate")
    elif (jugador1 == "piedra" and jugador2 == "tijera"):
        print("jugador uno gana")
    elif (jugador1 == "papel"  and jugador2 == "piedra"):
        print("jugador uno gana")
    elif (jugador1 == "tijera" and jugador2 == "papel"):
        print("jugador uno gana")
    else:
        print("jugador dos gana")
        