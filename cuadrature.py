import numpy as np

def gaussxw(N):
    """
    Calcula los puntos de colocación y pesos para la cuadratura de Gauss-Legendre.

    Args:
        N (int): Número de puntos de colocación.

    Returns:
        tuple:
            - x (ndarray): Puntos de colocación en [-1, 1].
            - w (ndarray): Pesos correspondientes.
    """
    x, w = np.polynomial.legendre.leggauss(N)
    return x, w


def gaussxwab(a, b, x, w):
    """
    Escala los puntos y pesos de la cuadratura Gauss-Legendre al intervalo [a, b].

    Args:
        a (float): Límite inferior de integración.
        b (float): Límite superior de integración.
        x (ndarray): Puntos de colocación en [-1, 1].
        w (ndarray): Pesos en [-1, 1].

    Returns:
        tuple:
            - x_ab (ndarray): Puntos escalados al intervalo [a, b].
            - w_ab (ndarray): Pesos escalados.
    """
    return 0.5 * (b - a) * x + 0.5 * (b + a), 0.5 * (b - a) * w


def FuncIntegrar(x):
    """
    Función a integrar: f(x) = x^6 - x^2 * sin(2x).

    Args:
        x (float or ndarray): Variable de integración.

    Returns:
        float or ndarray: 
                 Valor de la función evaluada en x.
    """
    return x**6 - x**2 * np.sin(2*x)


# Pruebas con distintos N
x_2, w_2 = gaussxw(2)
x_3, w_3 = gaussxw(3)
x_4, w_4 = gaussxw(4)
x_5, w_5 = gaussxw(5)
x_6, w_6 = gaussxw(6)

x_22, w_22 = gaussxwab(1, 3, x_2, w_2)
x_33, w_33 = gaussxwab(1, 3, x_3, w_3)
x_44, w_44 = gaussxwab(1, 3, x_4, w_4)
x_55, w_55 = gaussxwab(1, 3, x_5, w_5)
x_66, w_66 = gaussxwab(1, 3, x_6, w_6)

print(np.sum(FuncIntegrar(x_22) * w_22))
print(np.sum(FuncIntegrar(x_33) * w_33))
print(np.sum(FuncIntegrar(x_44) * w_44))
print(np.sum(FuncIntegrar(x_55) * w_55))
print(np.sum(FuncIntegrar(x_66) * w_66))
