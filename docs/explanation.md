# Explicación del método

## Cuadratura Gaussiana
La **cuadratura Gaussiana** es un método de integración numérica que aproxima una integral definida:

\[
I = \int_a^b f(x)\, dx \approx \sum_{i=1}^N w_i f(x_i)
\]

donde \(x_i\) son los puntos de colocación y \(w_i\) los pesos.
<br>
## Polinomios de Legendre
Los puntos \(x_i\) y pesos \(w_i\) se obtienen de los **polinomios de Legendre** \(P_N(x)\), que son ortogonales en el intervalo \([-1, 1]\).  
Los puntos de cuadratura corresponden a las raíces de dichos polinomios.
<br>
## Exactitud
Con \(N\) puntos, la cuadratura Gaussiana integra exactamente polinomios de grado hasta \(2N - 1\). En funciones no polinomiales, sigue proporcionando una excelente aproximación.
Por ejemplo, para que queremos resolver en teoria debería ser exacta para N = 4. Sin embargo, al tener un seno en el integrando no existe un N que haga que la cuadratura sea exacta ya que solo es exacta en polinomios.
