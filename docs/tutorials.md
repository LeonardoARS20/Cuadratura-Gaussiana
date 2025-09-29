# Tutorial de uso

En este tutorial veremos cómo utilizar el módulo `cuadrature.py` para resolver integrales definidas usando **cuadratura Gaussiana**.

---

## Importar el módulo

from cuadrature import gaussxw, gaussxwab, FuncIntegrar

---

##En este caso queremos resolver la integral en el intervalo [1, 3] 

a, b = 1, 3

---

##Utilizamos las funciones que hemos definido

x, w = gaussxw(4)       
x_44, w_44 = gaussxwab(1, 3, x, w)

---

##Evaluamos los pesos en la función a integrar

print(np.sum(FuncIntegrar(x_44) * w_44))

---

Resultado con N=4: 317.3453903341579
