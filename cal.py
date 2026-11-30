def calificaciones():
        cal = int(input("ingrese su calificacion: "))

        if cal >= 90 and cal < 101:
                print("Sacaste A")
        elif cal >= 80 and cal < 90:
                print("Sacaste B")
        elif cal >= 70 and cal < 80:
                print("Sacaste C")
        elif cal >= 60 and cal < 70:
                print("Sacaste D")
        elif cal >= 0 and cal < 60:
                print("Sacaste F")
        else:
                print("Introduciste un valor invalido :(")