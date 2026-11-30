#metodo de la burbuja (bubble sort) swap :3 dos ciclos for, mas sencillo pero menos efectivo

#para i=1 hasta n-1 hacer
#  para j = 1 hasta n-i hacer
#   si j > j+1 entonces
#     aux = j
#     j = j+1 
#     j+1 = aux
# n= lista
#j es el "lugar"

def orden():
    n = len(lista)
    for i in range(1, n):
        for j in range(0, n - 1):
            if lista[j] > lista[j + 1]:
                aux = lista[j]
                lista[j] = lista[j + 1]
                lista[j + 1] = aux
    return lista

lista = [1, 8, 5, 3, 2, 4, 7, 6]
orden()
print(lista)
