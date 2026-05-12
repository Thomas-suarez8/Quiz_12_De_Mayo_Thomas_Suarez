# Quiz clase 12 de Mayo
# hacer un programa que cree una funcion la cual pueda graficar un polinomio de grado n, el cual sera pasado por parametro. usando listas

import math
import matplotlib.pyplot as plt

print('Ingrese los coeficientes del polinomio')

grado = int(input('Ingrese el grado del polinomio: '))

coeficientes = []

for i in range(grado + 1):
    coeficiente = float(input(f"Coeficiente para x^{grado - i}: "))
    coeficientes.append(coeficiente)

def evaluar_polinomio(coeficientes, x):
    resultado = 0
    grado = len(coeficientes) - 1

    for i in range(len(coeficientes)):
        resultado += coeficientes[i] * (x ** (grado - i))

    return resultado

def graficar_polinomio(coeficientes):
    valores_x = []
    valores_y = []

    x = -10

    while x <= 10:
        y = evaluar_polinomio(coeficientes, x)

        valores_x.append(x)
        valores_y.append(y)

        x += 0.1

    plt.plot(valores_x, valores_y)

    plt.title('Gráfica del Polinomio')
    plt.xlabel('Eje X')
    plt.ylabel('Eje Y')
    plt.grid(True)

    plt.show()

graficar_polinomio(coeficientes)