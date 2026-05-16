# Explicación completa de `pso.py`

> Guía escrita como si un ingeniero senior le enseñara a un principiante técnico, paso a paso.

---

## 1. Explicación general

### ¿Qué problema resuelve?

Imagina que tienes un terreno montañoso lleno de valles y colinas. Tu misión es encontrar el punto más bajo del terreno (el valle más profundo). El problema es que el terreno es enorme y no puedes ver todo a la vez.

Este código resuelve exactamente ese tipo de problema, pero en matemáticas: dado que tienes una función matemática (una "montaña" o "paisaje" numérico), ¿cuáles son los valores de entrada que producen el resultado más pequeño posible?

Esto se llama **minimización de una función**, y es una de las tareas más comunes en ingeniería, inteligencia artificial y ciencias.

### ¿Qué hace de principio a fin?

1. Define tres funciones matemáticas distintas (tres "paisajes" distintos).
2. Usa un algoritmo llamado **PSO** (Particle Swarm Optimization, u Optimización por Enjambre de Partículas) para explorar esos paisajes.
3. Encuentra el punto de cada paisaje donde la función vale menos.
4. Imprime el resultado: qué valores de entrada producen ese mínimo.

### ¿Cuál es su objetivo principal?

Demostrar cómo el algoritmo PSO puede encontrar el mínimo de tres funciones matemáticas de dificultad creciente.

---

## 2. Flujo mental del programa

### Analogía: el enjambre de abejas

Piensa en un grupo de abejas buscando la flor con más néctar en un campo enorme.

- Cada **abeja** (= partícula) explora una zona del campo.
- Cada abeja recuerda el mejor lugar que ella misma encontró.
- Las abejas también se comunican: saben cuál fue el mejor lugar que encontró cualquier abeja del grupo.
- Con el tiempo, todo el enjambre converge hacia la zona con más néctar.

En este código:
- El "campo" es el rango de valores que pueden tomar las variables (por ejemplo, entre -10 y 10).
- Las "abejas" son partículas numéricas que prueban diferentes combinaciones de valores.
- La "flor con más néctar" es el punto donde la función matemática vale menos.

### Recorrido de ejecución

```
ENTRADA:
  - Una función matemática a minimizar
  - Límites inferior y superior para buscar (ej: -10 a 10)

PROCESO:
  1. PSO crea partículas aleatorias dentro del rango
  2. Evalúa la función en cada partícula
  3. Cada partícula se mueve hacia donde el grupo ha encontrado mejores resultados
  4. Repite muchas veces hasta converger

SALIDA:
  - xopt: los valores de entrada que minimizan la función
  - fopt: el valor mínimo encontrado de la función
```

---

## 3. Explicación por bloques

El código se divide en cuatro bloques principales:

| Bloque | Líneas | Qué hace |
|--------|--------|----------|
| Imports | 1-2 | Carga las herramientas externas necesarias |
| Función `objective` | 6-15 | Define el primer paisaje (simple) |
| Función `rastrigin` | 19-29 | Define el segundo paisaje (difícil) |
| Función `ackley` | 33-49 | Define el tercer paisaje (muy difícil) |
| Bloque principal | 52-63 | Ejecuta PSO en cada función e imprime resultados |

---

### Bloque 1: Imports (líneas 1-2)

```python
from pyswarm import pso
import numpy as np
```

**¿Qué hace?**
Carga dos herramientas externas antes de empezar. En Python, `import` es como abrir una caja de herramientas.

**`pyswarm`**: Una librería (biblioteca de código ya escrito) que implementa el algoritmo PSO. En lugar de programar el algoritmo desde cero, simplemente lo importamos.
- **`from pyswarm import pso`**: De la caja de herramientas `pyswarm`, saca solo la herramienta `pso`.

**`numpy`** (abreviado como `np`): La librería estándar para cálculos matemáticos en Python. Aporta arrays (listas numéricas eficientes), operaciones vectorizadas y funciones matemáticas como coseno, raíz cuadrada, etc.
- **`import numpy as np`**: Importa numpy pero le da el alias `np` para escribir menos. En lugar de `numpy.cos(...)`, escribes `np.cos(...)`.

---

### Bloque 2: Función `objective` (líneas 6-15)

```python
def objective(x: np.ndarray) -> np.float64:
    return x[0]**2 + x[1]**2
```

**Visión general:** Define la función matemática más simple posible: `f(x, y) = x² + y²`.

**¿Cómo es su paisaje?** Es un cuenco perfecto (como un bol de sopa). El punto más bajo es exactamente en (0, 0), donde la función vale 0. Es fácil de minimizar porque no tiene trampas.

**Línea por línea:**

```python
def objective(x: np.ndarray) -> np.float64:
```
- `def`: Declara que aquí empieza una función.
- `objective`: El nombre de la función.
- `x: np.ndarray`: El parámetro `x` se espera que sea un array de numpy. Esto es solo una **anotación de tipo** (una pista), no una obligación técnica.
  - **Array**: Una lista de números, como `[2.5, -1.3]`. Es distinto a una lista normal de Python porque permite operaciones matemáticas vectorizadas más rápidas.
- `-> np.float64`: Esta función devuelve un número decimal de 64 bits. También es solo una anotación informativa.

```python
    return x[0]**2 + x[1]**2
```
- `x[0]`: El primer elemento del array (la variable x).
- `x[1]`: El segundo elemento del array (la variable y).
- `**2`: Elevar al cuadrado. `3**2 = 9`.
- Suma los dos cuadrados y devuelve el resultado.

**Ejemplo concreto:**
Si PSO prueba el punto `x = [3, -4]`:
```
objective([3, -4]) = 3² + (-4)² = 9 + 16 = 25
```

---

### Bloque 3: Función `rastrigin` (líneas 19-29)

```python
def rastrigin(x: np.ndarray) -> float:
    A = 10
    return A * len(x) + sum(xi**2 - A * np.cos(2 * np.pi * xi) for xi in x)
```

**Visión general:** La función de Rastrigin es una función de prueba estándar en optimización. A diferencia del cuenco simple, esta función tiene **miles de mínimos locales** (pequeños valles falsos) y un único mínimo global (el valle verdadero, que siempre está en el punto donde todos los valores son 0).

**¿Por qué es difícil?** Imagina que el terreno parece una tabla de huevos: está lleno de pequeños huecos. Muchos algoritmos caen en uno de esos huecos falsos y creen que llegaron al fondo. PSO trata de superar eso.

**Línea por línea:**

```python
    A = 10
```
Constante que controla cuánto "ondula" la función. Con `A=10`, los valles locales son profundos y engañosos. Es un valor estándar de esta función.

```python
    return A * len(x) + sum(xi**2 - A * np.cos(2 * np.pi * xi) for xi in x)
```

- `len(x)`: Cuántas variables hay en el array. Si `x = [1.2, -0.5]`, entonces `len(x) = 2`.
- `A * len(x)`: El desplazamiento base de la función. Asegura que el mínimo global sea exactamente 0.
- `sum(...for xi in x)`: Esto es una **comprensión generadora**. Itera sobre cada elemento de `x` y calcula algo.
  - Es equivalente a:
    ```python
    total = 0
    for xi in x:
        total += xi**2 - A * np.cos(2 * np.pi * xi)
    return A * len(x) + total
    ```
- `np.cos(2 * np.pi * xi)`: El coseno produce el efecto "ondulado" del terreno. `2 * np.pi` es un giro completo en radianes (360°).

**Ejemplo concreto con x = [1, 1]:**
```
A = 10
Para xi = 1: 1² - 10*cos(2π*1) = 1 - 10*cos(2π) = 1 - 10*1 = -9
Para xi = 1: igual → -9
Suma = -9 + -9 = -18
Resultado = 10*2 + (-18) = 20 - 18 = 2
```
El mínimo global es 0, en el punto [0, 0].

---

### Bloque 4: Función `ackley` (líneas 33-49)

```python
def ackley(x: np.ndarray) -> float:
    a = 20
    b = 0.2
    c = 2 * np.pi
    d = len(x)

    t1 = -a * np.exp(-b * np.sqrt(np.sum(x**2) / d))
    t2 = -np.exp(np.sum(np.cos(c * x)) / d)
    return t1 + t2 + a + np.e
```

**Visión general:** La función de Ackley es aún más difícil que Rastrigin. Tiene una enorme región plana (casi toda la superficie es igual) con un único fondo muy pronunciado en el origen. Los algoritmos tienden a desorientarse en la zona plana.

**Línea por línea:**

```python
    a = 20
    b = 0.2
    c = 2 * np.pi
    d = len(x)
```
Constantes y la dimensión del problema. `d` es cuántas variables tiene `x`.

```python
    t1 = -a * np.exp(-b * np.sqrt(np.sum(x**2) / d))
```
- `x**2`: Eleva cada elemento del array al cuadrado (numpy lo hace en todos a la vez).
- `np.sum(...)`: Suma todos los elementos del array.
- `np.sqrt(...)`: Raíz cuadrada.
- `np.exp(...)`: La función exponencial `e^x`.
- `t1` mide la "distancia al origen" de forma suavizada.

```python
    t2 = -np.exp(np.sum(np.cos(c * x)) / d)
```
- `np.cos(c * x)`: Aplica coseno a cada elemento multiplicado por `2π`.
- `t2` captura las oscilaciones del terreno.

```python
    return t1 + t2 + a + np.e
```
- `np.e`: La constante matemática `e ≈ 2.718`.
- La suma de las cuatro partes garantiza que el mínimo global esté en 0, cuando `x = [0, 0, 0]`.

---

### Bloque 5: Bloque principal (líneas 52-63)

```python
if __name__ == "__main__":
    xopt, fopt = pso(objective, lb=[-10, -10], ub=[10, 10])
    print(f"Ex1 -> x={xopt}, f={fopt:.4f}")
```

**`if __name__ == "__main__":`**
Este es un patrón muy común en Python. Significa: "Solo ejecuta este código si este archivo se corre directamente". Si otro archivo importara `pso.py` como módulo, este bloque no se ejecutaría.

**`pso(objective, lb=[-10, -10], ub=[10, 10])`**
Llama al algoritmo PSO con:
- `objective`: La función a minimizar.
- `lb`: Lower Bound (límite inferior). Ninguna partícula buscará por debajo de -10 en x ni en y.
- `ub`: Upper Bound (límite superior). Ninguna partícula buscará por encima de 10 en x ni en y.

**`xopt, fopt = ...`**
PSO devuelve dos cosas a la vez. Python permite asignarlas de una vez:
- `xopt`: Los valores de x que minimizan la función. Ej: `[0.0001, -0.0002]`.
- `fopt`: El valor mínimo encontrado. Ej: `0.0000`.

**`print(f"Ex1 -> x={xopt}, f={fopt:.4f}")`**
- `f"..."`: Un **f-string**, que permite insertar variables dentro de un texto.
- `{fopt:.4f}`: Muestra `fopt` con 4 decimales. El `:` inicia el formato, `4f` significa 4 decimales en punto flotante.

---

## 4. Sintaxis y librerías

| Elemento | Qué es | Por qué se usa aquí |
|----------|--------|---------------------|
| `from X import Y` | Importa solo `Y` de la librería `X` | Ahorra memoria: no carga toda la librería |
| `import X as Y` | Importa `X` con el alias `Y` | Conveniencia: `np` es más corto que `numpy` |
| `x: np.ndarray` | Anotación de tipo | Documenta qué tipo de dato espera la función |
| `-> float` | Anotación del valor de retorno | Documenta qué devuelve la función |
| `**` | Exponente | `3**2 = 9` |
| `x[0]` | Acceso a elemento de array | El índice 0 es el primer elemento |
| `sum(... for xi in x)` | Comprensión generadora | Forma compacta de iterar y sumar |
| `np.cos`, `np.exp`, `np.sqrt` | Funciones matemáticas de numpy | Trabajan sobre arrays enteros de golpe |
| `f"texto {var}"` | F-string | Interpolación de texto con variables |
| `{fopt:.4f}` | Formato de número | 4 decimales en un float |
| `if __name__ == "__main__":` | Guardia de ejecución | Solo corre si es el archivo principal |

### ¿Por qué numpy en vez de math?

La librería estándar `math` funciona para un número a la vez. Numpy trabaja sobre arrays enteros:

```python
import math
import numpy as np

x = [1, 2, 3]

# Con math (error):
# math.cos(x)  # No funciona con listas

# Con numpy (funciona):
np.cos(x)  # → [cos(1), cos(2), cos(3)] de golpe
```

---

## 5. Lógica interna

### ¿Por qué tres funciones de dificultad creciente?

El código está estructurado como ejercicios de validación del algoritmo PSO:

1. **`objective` (cuenco)**: Prueba básica. Si PSO no puede encontrar el mínimo de `x²+y²`, algo está muy mal.
2. **`rastrigin` (ondulada)**: Prueba de engaño. Verifica que PSO no caiga en mínimos locales.
3. **`ackley` (plana con spike)**: Prueba de precisión. Verifica que PSO pueda localizar el mínimo en una región plana engañosa.

### ¿Por qué se usan funciones matemáticas estándar (benchmark)?

Rastrigin y Ackley son funciones estándar de la literatura científica de optimización. Tienen propiedades conocidas, lo que permite comparar diferentes algoritmos entre sí de forma justa. Si un algoritmo nuevo dice "encontré el mínimo de Rastrigin en menos pasos que PSO", eso tiene un significado universal.

### ¿Qué hace PSO internamente?

```
1. Genera N partículas en posiciones aleatorias dentro de [lb, ub]
2. Evalúa f(partícula) para cada una
3. Para cada partícula:
   a. Recuerda su mejor posición personal (pbest)
   b. Conoce la mejor posición del grupo (gbest)
4. Actualiza la velocidad de cada partícula:
   velocidad = inercia * velocidad_actual
             + atracción_personal * (pbest - posición)
             + atracción_global  * (gbest - posición)
5. Mueve cada partícula: posición += velocidad
6. Repite desde el paso 2 hasta converger
```

---

## 6. Estado interno y datos

### Ejemplo de cómo cambian las variables en Ejercicio 1

Supón que PSO usa 3 partículas (en la realidad usa muchas más):

| Iteración | Partícula | Posición `x` | `f(x)` | Mejor global |
|-----------|-----------|--------------|--------|--------------|
| 0 (inicio)| P1 | [3.0, -2.0] | 13.0 | 13.0 |
| 0 | P2 | [-1.0, 4.0] | 17.0 | 13.0 |
| 0 | P3 | [0.5, 0.5] | 0.5 | **0.5** |
| 1 | P1 | [1.8, -1.1] | 4.45 | 0.5 |
| 1 | P2 | [-0.2, 2.0] | 4.04 | 0.5 |
| 1 | P3 | [0.2, 0.2] | 0.08 | **0.08** |
| ... | ... | ... | ... | ... |
| N | Todas | ≈[0, 0] | ≈0.0 | **≈0.0** |

Todas las partículas convergen hacia `[0, 0]`, el mínimo real.

### Variables clave y su rol

| Variable | Tipo | Descripción |
|----------|------|-------------|
| `x` | `np.ndarray` | Posición de una partícula (array de coordenadas) |
| `A` | `int` | Constante de la función Rastrigin |
| `xi` | `float` | Cada coordenada individual al iterar |
| `t1`, `t2` | `float` | Componentes separadas de Ackley para claridad |
| `xopt` | `np.ndarray` | Resultado: la mejor posición encontrada |
| `fopt` | `float` | Resultado: el valor mínimo de la función |

---

## 7. Traducción humana

### Función `objective` en lenguaje humano

```
Dame dos números.
Eleva cada uno al cuadrado.
Suma los cuadrados.
Devuelve esa suma.
```

### Función `rastrigin` en pseudocódigo

```
total = 0
Para cada número xi en la lista x:
    total += xi al cuadrado
    total -= 10 * coseno(2π * xi)
Devuelve 10 * (cuántos números hay) + total
```

### Llamada a PSO en lenguaje humano

```
Usa el algoritmo de enjambre para buscar el mínimo de 'objective'.
Busca solo en el cuadrado donde x e y van de -10 a 10.
Devuelve los valores [x, y] que dieron el resultado más pequeño,
y cuál fue ese resultado más pequeño.
```

### f-string explicado

```python
print(f"Ex1 -> x={xopt}, f={fopt:.4f}")
```
En lenguaje humano: "Imprime un texto que diga 'Ex1 -> x=', luego el valor de xopt, luego ', f=', luego fopt redondeado a 4 decimales."

---

## 8. Señala lo importante

### Partes críticas (no las ignores)

- **Las tres funciones**: Son el núcleo del problema. Sin entenderlas, no entiendes qué está minimizando.
- **Los parámetros `lb` y `ub`**: Definen el espacio de búsqueda. Si los cambias, el algoritmo busca en otra zona.
- **`xopt` y `fopt`**: Son los resultados. Todo el código existe para producir estos dos valores.

### Partes que puedes ignorar al principio

- Las **anotaciones de tipo** (`x: np.ndarray`, `-> float`): Son solo documentación, no afectan la ejecución.
- Los **docstrings** (los bloques de texto entre `"""`): Son comentarios extendidos para documentación.
- Los detalles internos de `t1` y `t2` en Ackley: Entiende que miden distancia y oscilación, pero no necesitas memorizar la fórmula.

### Conceptos que deberías aprender aparte

1. **Arrays de numpy**: Qué son, cómo se indexan, cómo se operan.
2. **Funciones matemáticas**: Coseno, exponencial, raíz cuadrada, qué representan.
3. **Mínimos locales vs mínimos globales**: Por qué es un problema difícil.
4. **Algoritmos metaheurísticos**: PSO, algoritmos genéticos, simulated annealing.
5. **F-strings en Python**: Formateo de cadenas de texto.

---

## 9. Errores comunes

### Lo que suele confundir

**1. Pensar que `x` es un número**
`x` es un array: `[2.5, -1.3]`. Por eso se accede con `x[0]` y `x[1]`, no directamente con `x`.

**2. Confundir `**` con `*`**
- `3 * 3 = 9` (multiplicación)
- `3 ** 2 = 9` (potencia)
Son distintos operadores.

**3. No entender la comprensión generadora**
```python
sum(xi**2 for xi in x)
```
Principiantes a veces leen esto como "suma algo llamado xi**2 para xi en x" sin entender que genera un valor por cada elemento. Es equivalente a:
```python
resultado = 0
for xi in x:
    resultado += xi**2
```

**4. Olvidar que numpy opera elemento a elemento**
```python
x = np.array([1, 2, 3])
x**2  # → [1, 4, 9]  — no es 6 (suma) ni [1,2,3]^2
```

### Errores que podrías cometer al modificar el código

| Modificación arriesgada | Consecuencia |
|-------------------------|--------------|
| Cambiar `lb` y `ub` a rangos muy grandes | PSO tarda más, puede no converger bien |
| Usar `x[2]` en `objective` cuando `lb` tiene 2 elementos | `IndexError`: el array solo tiene índices 0 y 1 |
| Pasar una función que no devuelve un número | PSO lanza un error interno difícil de depurar |
| Cambiar el número de dimensiones en `lb`/`ub` sin adaptar la función | Las dimensiones no coincidirán |

---

## 10. Resumen final

### Si tuvieras que explicárselo a alguien mañana

> "Este código demuestra un algoritmo de optimización llamado PSO (Enjambre de Partículas). Imagina un grupo de agentes que exploran un paisaje matemático en busca del punto más bajo. El código define tres paisajes de dificultad creciente:
>
> 1. Un cuenco simple (fácil de encontrar el mínimo).
> 2. Una superficie ondulada con muchas trampas (Rastrigin).
> 3. Una superficie plana con un único punto muy profundo (Ackley).
>
> Para cada paisaje, PSO lanza partículas, las deja explorar, las hace converger hacia las mejores zonas, y al final te dice: 'el mínimo está en este punto, y su valor es este número'. Es una forma de resolver problemas donde no puedes calcular el mínimo directamente con fórmulas."

### Diagrama mental del flujo

```
pso.py
│
├── Importar herramientas (pyswarm, numpy)
│
├── Definir función objetivo (cuenco simple)
├── Definir función Rastrigin (ondulada, difícil)
├── Definir función Ackley (plana con fondo profundo)
│
└── Bloque principal:
    ├── Correr PSO en función simple   → imprimir resultado
    ├── Correr PSO en Rastrigin        → imprimir resultado
    └── Correr PSO en Ackley           → imprimir resultado
```

---

*Documento generado para explicar `pso.py` a un lector sin conocimientos previos de optimización numérica.*
