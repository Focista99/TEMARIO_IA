# Cadenas de Markov — Guía para Principiantes

> Una explicación paso a paso del código `markov.py`, escrita como si un ingeniero senior te estuviera enseñando desde cero.

---

## 1. Explicación general

### ¿Qué problema resuelve?

Imagina que quieres predecir el tiempo de mañana. Sabes que si hoy hace sol, mañana hay un 70% de probabilidad de que también haga sol. Si hoy llueve, mañana hay un 60% de que siga lloviendo.

Eso es exactamente lo que hace este código, pero en abstracto: dado un sistema que cambia de estado en estado (A → B → C...), aprende las probabilidades de cada transición y luego puede responder:

- *"Si ahora estoy en el estado A, ¿dónde estaré dentro de 4 pasos?"*
- *"A largo plazo, ¿cuánto tiempo pasaré en cada estado?"*

### ¿Qué hace de principio a fin?

1. Recibe dos listas de estados: los estados en el momento `t` y los estados en el momento `t+1`.
2. Cuenta cuántas veces ocurre cada transición (ej. cuántas veces se fue de A a B).
3. Construye una **matriz de transición** con las probabilidades de pasar de un estado a otro.
4. Usa esa matriz para predecir el futuro a N pasos.
5. Calcula la **distribución estacionaria**: el equilibrio al que llega el sistema a largo plazo.

### Objetivo principal

Implementar un modelo de **Cadena de Markov** para:
- Estimar probabilidades de transición desde datos reales.
- Predecir el estado futuro.
- Encontrar el comportamiento a largo plazo del sistema.

---

## 2. Flujo mental del programa

```
ENTRADA:
  st  = ['A','B','C','A',...]   ← estados en el momento t
  st1 = ['B','C','A','D',...]   ← estados en el momento t+1

        ↓
  estimar_P()
  Cuenta transiciones → calcula probabilidades → genera matriz P

        ↓
  prediccion_n_pasos()
  Parte de un estado inicial → aplica la matriz N veces → distribución futura

        ↓
  dist_estacionario()
  Resuelve un sistema de ecuaciones → distribución de equilibrio a largo plazo

SALIDA:
  Matriz P, predicción a 4 pasos desde A, distribución estacionaria
```

**Analogía simple:** Piensa que los estados A, B, C, D son habitaciones de una casa. Cada minuto, una persona se mueve a otra habitación. El programa observa sus movimientos durante un rato, aprende con qué frecuencia pasa de cada habitación a otra, y luego predice en qué habitación estará dentro de 4 minutos.

---

## 3. Explicación por bloques

### Bloque 1 — Importaciones (líneas 1–2)

```python
import numpy as np
from collections import defaultdict
```

**¿Qué hace?** Carga las herramientas externas que necesita el programa.

**Línea a línea:**

- `import numpy as np`
  Carga la librería NumPy y le da el alias `np`. NumPy es la librería estándar de Python para cálculo numérico y matrices. Sin ella, operar con matrices de probabilidades sería muy tedioso.

- `from collections import defaultdict`
  Importa solo la clase `defaultdict` del módulo `collections`. Un `defaultdict` es como un diccionario normal, pero si intentas acceder a una clave que no existe, en vez de dar error, crea esa clave automáticamente con un valor por defecto.

---

### Bloque 2 — Datos de entrada (líneas 4–7)

```python
st  = ['A','B','C','A','B','C','D','D','A','B','A','D','D','C']
st1 = ['B','C','A','D','D','A','D','C','A','C','C','C','D','B']
estados = ["A", "B", "C", "D"]
```

**¿Qué hace?** Define los datos con los que trabajará el programa.

**Línea a línea:**

- `st` — lista de estados observados en el instante `t` (ahora).
- `st1` — lista de estados observados en el instante `t+1` (un paso después).
- Cada posición i de `st` y `st1` forma un par: "desde `st[i]` se fue a `st1[i]`".
  - Ejemplo: posición 0 → de A fue a B. Posición 1 → de B fue a C.
- `estados` — todos los estados posibles del sistema.

---

### Bloque 3 — Función `estimar_P` (líneas 9–32)

```python
def estimar_P(st, st1, estados):
```

**¿Qué hace?** Construye la **matriz de transición** contando con qué frecuencia se pasa de cada estado a cada otro, y convirtiéndolo en probabilidades.

**Línea a línea:**

```python
n = len(estados)
```
Guarda el número de estados (4 en este caso: A, B, C, D).

```python
cnt = defaultdict(lambda: defaultdict(int))
```
Crea una estructura de conteo anidada. `cnt['A']['B']` guardará cuántas veces se fue del estado A al estado B. Si la clave no existe, empieza en 0 automáticamente.

```python
for s, s_next in zip(st, st1):
    cnt[s][s_next] += 1
```
Recorre los pares de estados simultáneamente y cuenta cada transición.
- `zip(st, st1)` empareja elemento a elemento las dos listas.
- En cada iteración, `s` es el estado actual y `s_next` el siguiente.

```python
P = np.zeros((n, n))
```
Crea una matriz de ceros de tamaño 4×4 (una fila y columna por estado).

```python
for i, si in enumerate(estados):
    total = sum(cnt[si].values())
    for j, sj in enumerate(estados):
        P[i,j] = cnt[si][sj] / total if total > 0 else 0
```
Para cada par de estados (origen `si`, destino `sj`), divide el conteo de esa transición entre el total de salidas desde `si`. Así convierte conteos en probabilidades. La condición `if total > 0` evita dividir por cero.

```python
return P
```
Devuelve la matriz de transición completa.

---

### Bloque 4 — Función `prediccion_n_pasos` (líneas 34–49)

```python
def prediccion_n_pasos(P, idx0, n, estados):
```

**¿Qué hace?** Dado un estado de partida y un número de pasos, calcula la distribución de probabilidad sobre todos los estados después de N pasos.

**Línea a línea:**

```python
v0 = np.zeros(len(estados))
v0[idx0] = 1
```
Crea un vector de distribución inicial. El estado inicial tiene probabilidad 1 (certeza), el resto 0.
- Ejemplo: si empezamos en A (índice 0) → `v0 = [1, 0, 0, 0]`

```python
vn = v0 @ np.linalg.matrix_power(P, n)
```
Aplica la matriz de transición N veces.
- `np.linalg.matrix_power(P, n)` eleva la matriz P a la potencia N (la multiplica por sí misma N veces).
- `@` es el operador de multiplicación matricial en Python.
- El resultado es el vector de probabilidades después de N pasos.

```python
return dict(zip(estados, vn.round(4)))
```
Convierte el vector de probabilidades en un diccionario legible con los nombres de los estados como claves.

---

### Bloque 5 — Función `dist_estacionario` (líneas 51–65)

```python
def dist_estacionario(P):
```

**¿Qué hace?** Calcula la distribución estacionaria: la distribución de probabilidad a la que converge el sistema a largo plazo, sin importar dónde empezó.

**Línea a línea:**

```python
n = P.shape[0]
```
Obtiene el número de filas (estados) de la matriz.

```python
A = np.vstack([P.T - np.eye(n), np.ones(n)])
```
Construye el sistema de ecuaciones que define la distribución estacionaria.
- `P.T` es la transpuesta de P (filas y columnas intercambiadas).
- `np.eye(n)` es la matriz identidad (unos en la diagonal, ceros en el resto).
- `P.T - np.eye(n)` representa la ecuación `πP = π` reescrita como `π(P - I) = 0`.
- `np.ones(n)` añade la restricción de que todas las probabilidades sumen 1.
- `np.vstack` apila estas filas verticalmente en una sola matriz.

```python
b = np.append(np.zeros(n), 1)
```
El lado derecho del sistema de ecuaciones: ceros (de `πP = π`) y un 1 (de `suma = 1`).

```python
pi, *_ = np.linalg.lstsq(A, b, rcond=None)
```
Resuelve el sistema de ecuaciones por mínimos cuadrados.
- `lstsq` significa "least squares" (mínimos cuadrados): encuentra la mejor solución al sistema.
- `pi` recibe la solución (la distribución estacionaria).
- `*_` descarta el resto de valores que devuelve la función (residuos, rango, etc.) que no nos interesan.

```python
return dict(zip(estados, pi.round(4)))
```
Devuelve la distribución como diccionario con nombres de estados.

---

### Bloque 6 — Punto de entrada (líneas 67–71)

```python
if __name__ == "__main__":
```

**¿Qué hace?** Este bloque solo se ejecuta cuando corres el archivo directamente (no cuando lo importas desde otro archivo). Es la "función principal" del programa.

```python
P = estimar_P(st, st1, estados)
print("Matriz P: "); print(np.round(P, 3))
print("Pred t + 4 desde A: ", prediccion_n_pasos(P, 0, 4, estados))
print("Dist estacionaria: ", dist_estacionario(P))
```
Llama a las tres funciones en orden y muestra los resultados por pantalla.

---

## 4. Sintaxis y librerías

| Elemento | ¿Qué es? | ¿Por qué se usa aquí? |
|---|---|---|
| `numpy` | Librería de cálculo numérico y matrices | Para crear y operar con la matriz de probabilidades |
| `defaultdict` | Diccionario con valor por defecto automático | Para contar transiciones sin comprobar si la clave existe |
| `zip()` | Empareja dos listas elemento a elemento | Para iterar `st` y `st1` juntos |
| `enumerate()` | Itera una lista dando índice y valor | Para saber el índice (i, j) de cada estado |
| `@` | Operador de multiplicación matricial | Para aplicar la matriz de transición al vector |
| `np.linalg.matrix_power` | Eleva una matriz a potencia N | Para simular N pasos de la cadena |
| `np.linalg.lstsq` | Resuelve sistema de ecuaciones lineales | Para encontrar la distribución estacionaria |
| `np.vstack` | Apila matrices verticalmente | Para construir el sistema de ecuaciones |
| `*_` | Descarta valores de retorno | Para ignorar salidas de `lstsq` que no se necesitan |
| `lambda` | Función anónima de una línea | Para definir el valor por defecto del `defaultdict` anidado |

---

## 5. Lógica interna

### ¿Por qué elevar la matriz a potencia N?

La clave matemática del programa es esta: si `v0` es tu distribución inicial (ej. `[1,0,0,0]` para empezar en A), entonces después de N pasos la distribución es:

```
v_N = v0 × P^N
```

Elevar P a la potencia N es equivalente a aplicar la matriz una vez por cada paso. Es más eficiente que multiplicar en un bucle.

### ¿Por qué existe una distribución estacionaria?

En muchas cadenas de Markov, sin importar dónde empieces, después de muchos pasos siempre terminas con la misma distribución de probabilidad. Es como si el sistema "olvidara" de dónde vino.

Matemáticamente, la distribución estacionaria `π` es aquella que satisface: `πP = π` (si ya estás en equilibrio, un paso más no cambia nada). El código resuelve ese sistema de ecuaciones.

### Patrón importante: separación de responsabilidades

El autor divide el código en tres funciones con responsabilidades claras:
- **`estimar_P`** → aprende del pasado (datos observados)
- **`prediccion_n_pasos`** → predice el futuro corto plazo
- **`dist_estacionario`** → predice el comportamiento a largo plazo

---

## 6. Estado interno y datos

### Cómo evoluciona `cnt` durante `estimar_P`

Pares procesados de `zip(st, st1)`:

| Paso | s | s_next | cnt actualizado |
|------|---|--------|-----------------|
| 1 | A | B | cnt[A][B] = 1 |
| 2 | B | C | cnt[B][C] = 1 |
| 3 | C | A | cnt[C][A] = 1 |
| 4 | A | D | cnt[A][D] = 1 |
| 5 | B | D | cnt[B][D] = 1 |
| ... | ... | ... | ... |

### Ejemplo de matriz P resultante (simplificada)

```
     A      B      C      D
A [0.25   0.25   0.0    0.50 ]
B [0.0    0.0    0.33   0.67 ]
C [0.5    0.0    0.0    0.50 ]
D [0.0    0.25   0.5    0.25 ]
```

Cada fila suma 1.0 (son probabilidades). La fila A dice: desde A hay 25% de ir a A, 25% a B, 0% a C, 50% a D.

### Evolución del vector de predicción desde A

| Pasos | A | B | C | D |
|-------|-----|-----|-----|-----|
| t=0 (inicio) | 1.0 | 0.0 | 0.0 | 0.0 |
| t=1 | 0.25 | 0.25 | 0.0 | 0.50 |
| t=2 | ... | ... | ... | ... |
| t=4 | (resultado final mostrado por pantalla) |

---

## 7. Traducción humana

### `estimar_P` en lenguaje humano

```
Para cada par (estado_actual, estado_siguiente):
    anota que ocurrió esa transición

Para cada estado de origen:
    cuenta cuántas veces saliste de él
    para cada estado de destino:
        probabilidad = veces que fuiste allí / total de salidas
```

### `prediccion_n_pasos` en lenguaje humano

```
Empieza con certeza total en el estado inicial
Aplica las reglas de transición N veces seguidas
Devuelve la probabilidad de estar en cada estado
```

### `dist_estacionario` en lenguaje humano

```
Encuentra la distribución que, al aplicarle las reglas de transición, no cambia
(el equilibrio del sistema)
Impone además que todas las probabilidades sumen 1
Resuelve el sistema matemático resultante
```

### La línea más difícil, explicada

```python
pi, *_ = np.linalg.lstsq(A, b, rcond=None)
```

En lenguaje humano:

```
Resuelve el sistema de ecuaciones Ax = b
Guarda la solución en 'pi'
Ignora el resto de información que devuelve la función (residuos, etc.)
```

---

## 8. Señala lo importante

### Partes críticas (no te las saltes)

- **`estimar_P`** — todo el programa depende de esta función. Si la matriz está mal, todo lo demás está mal.
- La fórmula `v0 @ np.linalg.matrix_power(P, n)` — es el corazón matemático de la predicción.
- La condición `if total > 0 else 0` — sin ella, el programa fallaría si un estado nunca aparece como origen.

### Partes que puedes ignorar al principio

- `rcond=None` en `lstsq` — es un parámetro técnico para suprimir una advertencia. No afecta el resultado.
- `*_` — solo descarta valores de retorno irrelevantes.
- Los detalles de `np.vstack` en `dist_estacionario` — entiende qué hace la función, no cómo construye las ecuaciones.

### Conceptos que deberías aprender aparte

1. **Álgebra lineal básica** — matrices, multiplicación matricial, transpuesta.
2. **Probabilidad condicional** — `P(B|A)` = probabilidad de B dado A.
3. **Cadenas de Markov** — el concepto central del programa.
4. **NumPy** — al menos sus operaciones básicas con arrays y matrices.

---

## 9. Errores comunes

### Lo que suele confundir a principiantes

1. **Confundir `st` y `st1`**: son listas paralelas, no independientes. `st[i]` y `st1[i]` siempre van juntos.

2. **El operador `@`**: no es multiplicación elemento a elemento (`*`), es multiplicación matricial. Son cosas muy distintas.

3. **`enumerate` vs `zip`**: `enumerate` da `(índice, valor)`, `zip` empareja dos listas. Aquí se usan para cosas distintas.

4. **`defaultdict(lambda: defaultdict(int))`**: el doble anidamiento es para tener un diccionario de diccionarios. `cnt['A']` es otro diccionario, `cnt['A']['B']` es un número.

5. **La distribución estacionaria**: no es la distribución después de N pasos — es el límite matemático cuando N tiende a infinito.

### Errores que podrías cometer al modificar el código

- **Cambiar el orden de `estados`** sin actualizar `idx0` en la llamada: si reordenas los estados, el índice 0 ya no será A.
- **Usar listas de distinto tamaño** para `st` y `st1`: `zip` se detiene al acabar la lista más corta, silenciosamente ignorando datos.
- **Añadir un estado a `estados` que no aparece en los datos**: creará una fila de ceros en P, que causará errores en `dist_estacionario` (división por cero).
- **Modificar `P` entre funciones**: la misma matriz se pasa a las tres funciones; si la modificas en una, afecta a las demás.

---

## 10. Resumen final

### Si tuvieras que explicárselo a alguien mañana

Este programa resuelve una pregunta: *"Dado un sistema que salta entre estados, ¿a dónde irá en el futuro?"*

**Lo que hace en 3 pasos:**

1. **Aprende del pasado**: mira secuencias de estados observados y construye una tabla de probabilidades — "desde A, el 50% de las veces voy a D".

2. **Predice el futuro cercano**: usando esa tabla, calcula dónde estarás exactamente después de N pasos si partes de un estado conocido.

3. **Predice el equilibrio a largo plazo**: calcula a qué distribución converge el sistema si lo dejas correr infinitamente.

**La herramienta matemática central** es la **matriz de transición P**: una tabla donde `P[i][j]` es la probabilidad de pasar del estado i al estado j en un solo paso. Elevar esta matriz a la potencia N simula N pasos de golpe.

**El modelo que implementa** se llama **Cadena de Markov**: un proceso donde el futuro solo depende del estado actual, no del historial completo. Es uno de los modelos probabilísticos más usados en ciencia, ingeniería y machine learning.

---

## Estructura del archivo

```
markov.py
├── Imports                    # numpy y defaultdict
├── Datos de entrada           # st, st1, estados
├── estimar_P()                # Construye la matriz de transición
├── prediccion_n_pasos()       # Predicción a N pasos
├── dist_estacionario()        # Distribución de equilibrio
└── __main__                   # Ejecución y resultados
```

## Cómo ejecutar

```bash
python markov.py
```

**Salida esperada:**
```
Matriz P:
[[...]]
Pred t + 4 desde A:  {'A': ..., 'B': ..., 'C': ..., 'D': ...}
Dist estacionaria:   {'A': ..., 'B': ..., 'C': ..., 'D': ...}
```
