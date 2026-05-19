# Explicación de `alejandro_pso.py`

> Guía para principiantes técnicos, escrita como si un ingeniero senior te lo explicara en persona.

---

## 1. Explicación general

### ¿Qué problema resuelve este código?

Imagina que tienes una montaña rusa de valores matemáticos — una función que sube y baja formando miles de picos y valles. Tu objetivo es encontrar **el punto más bajo de toda esa superficie** (el mínimo global). El problema es que hay muchos mínimos falsos (valles pequeños) que pueden confundirte y hacerte creer que ya encontraste el mejor.

Este código resuelve ese problema usando una técnica llamada **PSO (Particle Swarm Optimization)**, que en español significa **Optimización por Enjambre de Partículas**.

### ¿Qué hace de principio a fin?

1. Define una función matemática difícil de minimizar (llamada **Rastrigin**).
2. Lanza un grupo de "partículas" (agentes virtuales) que vuelan por el espacio buscando el mínimo.
3. Primero lo hace con parámetros por defecto.
4. Luego prueba **todas las combinaciones posibles de configuración** para encontrar cuál ajuste da los mejores resultados.

### ¿Cuál es su objetivo principal?

Encontrar la combinación óptima de parámetros para que el algoritmo PSO resuelva el problema lo mejor posible.

---

## 2. Flujo mental del programa

Piensa en esto como una competición de exploradores:

```
[Configuración de parámetros]
        ↓
[Definir la función que queremos minimizar - Rastrigin]
        ↓
[FASE 1: Exploración rápida sin configuración especial]
        ↓
[FASE 2: Exploración exhaustiva probando TODAS las combinaciones de ajustes]
        ↓
[Guardar la mejor combinación encontrada]
        ↓
[Imprimir resultados]
```

**Analogía:** Es como si quisieras encontrar el mejor ajuste de volumen, bajos y agudos de un ecualizador de música. En la FASE 1, usas los ajustes de fábrica. En la FASE 2, pruebas todas las combinaciones posibles de cada perilla para encontrar cuál suena mejor.

---

## 3. Explicación por bloques

### Bloque 1: Importaciones (líneas 1-3)

```python
from pyswarm import pso
import numpy as np
import itertools
```

**Qué hace:** Carga las herramientas que el programa necesita antes de hacer cualquier cosa.

#### Línea por línea:

- `from pyswarm import pso`
  - `pyswarm` es una librería (conjunto de herramientas) que implementa el algoritmo PSO.
  - `pso` es la función principal que lanza el enjambre de partículas.
  - Es como importar una calculadora: no la fabricas tú, la usas.

- `import numpy as np`
  - `numpy` es la librería matemática más usada en Python.
  - `as np` es un alias (apodo corto) para no escribir `numpy` cada vez.
  - Se usa aquí para calcular cosenos, sumas y medias.

- `import itertools`
  - Librería estándar de Python para crear combinaciones, permutaciones y productos de listas.
  - Se usa para generar todas las combinaciones de parámetros sin escribirlas a mano.

---

### Bloque 2: Diccionario de configuración (líneas 5-10)

```python
pso_config = {
    'swarmsize': [50, 100, 200, 500],
    'phip':      [0.5, 0.7, 1.1, 1.5],
    'phig':      [0.5, 0.7, 1.1, 1.5],
    'omega':     [0.3, 0.5, 0.7, 0.8]
}
```

**Qué hace:** Define una "caja de herramientas" con los valores que queremos probar para cada parámetro del algoritmo PSO.

#### ¿Qué significa cada parámetro?

| Parámetro    | Significado                          | Analogía                                               |
|--------------|--------------------------------------|--------------------------------------------------------|
| `swarmsize`  | Número de partículas en el enjambre  | Cuántos exploradores envías al mapa                    |
| `phip`       | Fuerza de atracción hacia la mejor posición personal | Qué tanto recuerdas tu mejor momento personal |
| `phig`       | Fuerza de atracción hacia la mejor posición global   | Qué tanto sigues al mejor del grupo          |
| `omega`      | Inercia: velocidad de cambio de dirección            | Qué tan terco eres para cambiar de rumbo     |

**¿Por qué un diccionario?** Un diccionario (`{}`) en Python es como una agenda: cada clave (nombre) apunta a un valor. Aquí, cada clave apunta a una lista de opciones.

---

### Bloque 3: La función Rastrigin (líneas 12-15)

```python
def rastrigin(x):
    A = 10
    n = len(x)
    return A * n + np.sum(x**2 - A * np.cos(2 * np.pi * x))
```

**Qué hace:** Define la función matemática que el algoritmo intentará minimizar.

#### Línea por línea:

- `def rastrigin(x):` — Define una función llamada `rastrigin` que recibe un vector `x` (lista de números).
- `A = 10` — Una constante fija que aparece en la fórmula matemática.
- `n = len(x)` — Cuenta cuántas dimensiones tiene el problema (cuántos números tiene `x`).
- `return A * n + np.sum(x**2 - A * np.cos(2 * np.pi * x))` — Aplica la fórmula y devuelve un número.

#### ¿Por qué la función Rastrigin?

La función Rastrigin es famosa en optimización porque es **muy difícil**. Tiene muchos valles pequeños (mínimos locales) que engañan a los algoritmos. Tiene esta forma visual:

```
Valor
  ^
  |  /\/\/\/\/\
  | /          \
  |/            \____/
  +-------------------> posición
          ^ mínimo global aquí
```

El mínimo real está en `x = [0, 0, ..., 0]` con valor `0`.

---

### Bloque 4: Fase 1 — PSO sin configuración especial (líneas 17-28)

```python
if __name__ == '__main__':

    dimensiones = 2
    lb = [-32] * dimensiones
    ub = [32] * dimensiones

    best_po, best_val = pso(rastrigin, lb, ub)

    print("PSO sin Itertools")
    print(f"Mejor posicion: {best_po}")
    print(f"Mejor Valor: {best_val}")
```

**Qué hace:** Ejecuta el PSO una sola vez con parámetros por defecto.

#### Línea por línea:

- `if __name__ == '__main__':` — Esta condición garantiza que el código solo se ejecute cuando corres el archivo directamente (no si lo importas desde otro archivo). Es una buena práctica estándar en Python.
- `dimensiones = 2` — El problema será en 2 dimensiones (como un plano X-Y).
- `lb = [-32] * dimensiones` — Límite inferior (lower bound). `[-32] * 2` = `[-32, -32]`. Las partículas no pueden ir más allá de -32 en ninguna dimensión.
- `ub = [32] * dimensiones` — Límite superior (upper bound). Las partículas no pueden ir más allá de 32.
- `best_po, best_val = pso(rastrigin, lb, ub)` — Lanza el enjambre y recibe dos resultados: la posición del mejor punto encontrado y su valor.
- Las líneas `print(...)` muestran los resultados.

#### ¿Qué es `f"..."` en los prints?

Es un **f-string** (formatted string). El texto entre `{}` se reemplaza automáticamente por el valor de la variable:

```python
nombre = "mundo"
print(f"Hola {nombre}")  # Imprime: Hola mundo
```

---

### Bloque 5: Fase 2 — PSO con búsqueda exhaustiva usando itertools (líneas 30-65)

```python
dimensiones = 2
lb = [-32] * dimensiones
ub = [32] * dimensiones

max_iters = 5

best_v = 1e100
best_p = []
best_comb = {}

for s, pp, pg, o in itertools.product(pso_config['swarmsize'], pso_config['phip'], pso_config['phig'], pso_config['omega']):
    best_v_local = 1e100
    best_p_local = []
    results = []

    for _ in range(max_iters):
        best_pos, best_value = pso(rastrigin, lb, ub, swarmsize=s, phig=pg, phip=pp, omega=o)
        results.append(best_value)

        if best_value < best_v_local:
            best_v_local = best_value
            best_p_local = best_pos
    
    avg = np.mean(results)

    if avg < best_v:
        best_v = avg
        best_p = best_p_local
        best_comb = {'swarmsize':s, 'phip': pp, 'phig': pg, 'omega': o}
```

**Qué hace:** Prueba todas las combinaciones posibles de parámetros y guarda cuál da los mejores resultados en promedio.

#### Inicialización de variables:
- `best_v = 1e100` — Valor inicial "infinito" (1 seguido de 100 ceros). Se usa como punto de comparación: cualquier valor real será menor.
- `best_p = []` — Lista vacía donde guardaremos la mejor posición encontrada.
- `best_comb = {}` — Diccionario vacío donde guardaremos la mejor combinación de parámetros.

#### El bucle principal con `itertools.product`:

```python
for s, pp, pg, o in itertools.product(pso_config['swarmsize'], pso_config['phip'], pso_config['phig'], pso_config['omega']):
```

`itertools.product` genera el **producto cartesiano** de todas las listas. Es como hacer todas las combinaciones posibles de 4 parámetros:

```
swarmsize: [50, 100, 200, 500]       → 4 opciones
phip:      [0.5, 0.7, 1.1, 1.5]     → 4 opciones
phig:      [0.5, 0.7, 1.1, 1.5]     → 4 opciones
omega:     [0.3, 0.5, 0.7, 0.8]     → 4 opciones

Total: 4 × 4 × 4 × 4 = 256 combinaciones
```

Cada iteración del bucle, `s`, `pp`, `pg`, `o` toman una combinación distinta.

#### El bucle interno:

```python
for _ in range(max_iters):
```

- `_` es una variable "descartable" — cuando no necesitas usar el índice del bucle, se usa `_` por convención.
- `range(5)` genera los números [0, 1, 2, 3, 4], por lo que el bucle repite 5 veces.
- Se repite cada combinación 5 veces porque el PSO tiene aleatoriedad — probar varias veces da un resultado más fiable.

#### La comparación y actualización:

```python
if best_value < best_v_local:
    best_v_local = best_value
    best_p_local = best_pos
```

Si el valor actual es mejor (más pequeño) que el mejor local registrado, lo reemplaza.

```python
avg = np.mean(results)
if avg < best_v:
    best_v = avg
    best_p = best_p_local
    best_comb = {'swarmsize':s, 'phip': pp, 'phig': pg, 'omega': o}
```

Al terminar las 5 repeticiones, calcula el promedio (`np.mean`) de los resultados y lo compara con el mejor global. Si es mejor, actualiza el campeón.

---

## 4. Sintaxis y librerías

### Sintaxis que puede confundir

| Expresión              | Significado                                                  |
|------------------------|--------------------------------------------------------------|
| `[-32] * 2`            | Repite el elemento 2 veces: `[-32, -32]`                    |
| `x**2`                 | Potencia: `x` al cuadrado                                   |
| `np.sum(...)`          | Suma todos los elementos de un array                         |
| `np.cos(...)`          | Coseno (función trigonométrica)                              |
| `np.pi`                | El número π (3.14159...)                                     |
| `1e100`                | Notación científica: 1 × 10^100 (un número enorme)          |
| `f"texto {variable}"`  | String con variables incrustadas                             |
| `for _ in range(n):`   | Bucle n veces sin usar el índice                            |
| `{'clave': valor}`     | Diccionario de Python                                        |

### Librerías usadas

#### `pyswarm`
- **¿Qué es?** Una librería de Python que implementa el algoritmo PSO.
- **¿Por qué se usa aquí?** Para no tener que programar el PSO desde cero.
- **¿Alternativa?** Programar el PSO manualmente, usar `scipy.optimize`, o usar `DEAP`.

#### `numpy` (importado como `np`)
- **¿Qué es?** La librería matemática y de arrays más popular de Python.
- **¿Por qué se usa aquí?** Para calcular cosenos (`np.cos`), sumas vectoriales (`np.sum`) y promedios (`np.mean`).
- **¿Alternativa?** Python puro con `math`, pero sería más lento y verboso.

#### `itertools`
- **¿Qué es?** Librería estándar de Python para operaciones con iteradores.
- **¿Por qué se usa aquí?** `itertools.product` genera automáticamente todas las combinaciones de parámetros.
- **¿Alternativa?** Cuatro bucles `for` anidados (mucho más código y menos legible).

---

## 5. Lógica interna

### ¿Por qué usar PSO para Rastrigin?

La función Rastrigin tiene cientos de mínimos locales (trampas). Métodos clásicos como el descenso por gradiente se quedarían atascados en el primer valle que encuentren. PSO, en cambio, explora múltiples puntos al mismo tiempo, con mayor probabilidad de escapar de esas trampas.

### ¿Por qué probar todas las combinaciones?

El PSO es sensible a sus parámetros. Una configuración mala puede dar resultados pobres. En lugar de elegir parámetros "a ojo", el código hace un **grid search** (búsqueda en rejilla): prueba sistemáticamente todas las combinaciones y deja que los datos decidan cuál es mejor.

### ¿Por qué repetir cada combinación 5 veces?

El PSO tiene aleatoriedad interna (las partículas se inicializan en posiciones aleatorias). Si lo corres una sola vez, el resultado puede ser un golpe de suerte o mala suerte. Al probar 5 veces y promediar, obtienes una medida más estable del rendimiento real de esa configuración.

### Patrón usado: Grid Search

Este es un patrón clásico en Machine Learning para ajuste de hiperparámetros:

```
Para cada combinación posible de configuraciones:
    Evaluar el modelo varias veces
    Guardar la media de resultados
    Si es la mejor hasta ahora → guardarla como campeona
```

---

## 6. Estado interno y datos

### Cómo cambian las variables durante la Fase 2

Supón que estamos en la iteración donde `s=50, pp=0.5, pg=0.5, o=0.3`:

| Repetición | `best_value` devuelto | `results` acumulado     | `best_v_local` |
|------------|----------------------|-------------------------|----------------|
| 1          | 0.995               | [0.995]                 | 0.995          |
| 2          | 1.230               | [0.995, 1.230]          | 0.995          |
| 3          | 0.001               | [0.995, 1.230, 0.001]   | 0.001          |
| 4          | 0.450               | [..., 0.450]            | 0.001          |
| 5          | 0.780               | [..., 0.780]            | 0.001          |

Al final: `avg = np.mean([0.995, 1.230, 0.001, 0.450, 0.780])` ≈ **0.691**

Si 0.691 < `best_v` global actual → esta combinación se convierte en la campeona.

### Ejemplo concreto del producto cartesiano

```python
itertools.product([1, 2], ['a', 'b'])
# Genera: (1,'a'), (1,'b'), (2,'a'), (2,'b')
```

Con los 4 parámetros del código, genera 256 tuplas del tipo:
```
(50, 0.5, 0.5, 0.3)
(50, 0.5, 0.5, 0.5)
(50, 0.5, 0.5, 0.7)
...
(500, 1.5, 1.5, 0.8)
```

---

## 7. Traducción humana

### La función Rastrigin en pseudocódigo

```
FUNCIÓN rastrigin(lista_de_posiciones):
    constante = 10
    numero_de_dimensiones = longitud(lista_de_posiciones)
    
    resultado = constante × numero_de_dimensiones
    Para cada posición en lista_de_posiciones:
        resultado += posición² - constante × cos(2π × posición)
    
    DEVOLVER resultado
```

### El bucle principal en lenguaje humano

```
Para cada combinación posible de (tamaño_enjambre, phip, phig, omega):
    
    Crea una lista vacía de resultados
    
    Repite 5 veces:
        Lanza el enjambre con esa combinación
        Guarda el mejor valor encontrado
        Si es mejor que el local → actualiza el local
    
    Calcula el promedio de los 5 resultados
    
    Si el promedio es mejor que el mejor global hasta ahora:
        Actualiza el campeón global con esta combinación
```

---

## 8. Señala lo importante

### Partes críticas (no te las saltes)

1. **La función `rastrigin`** — Es el corazón del problema. Sin entenderla, no entiendes qué se está optimizando.
2. **`itertools.product`** — Es el mecanismo que genera las 256 combinaciones. Sin él, habría 4 bucles `for` anidados.
3. **La doble comparación** (`best_v_local` vs `best_v`) — Distingue entre el mejor de una combinación y el mejor global.

### Partes que puedes ignorar al principio

- La fórmula matemática exacta de Rastrigin — solo importa saber que es difícil de minimizar.
- El valor exacto de los parámetros en `pso_config` — son valores de ejemplo, no tienen magia.
- `if __name__ == '__main__':` — Es una buena práctica, pero puedes ignorarla para entender la lógica.

### Conceptos para aprender aparte

1. **Algoritmo PSO** — Cómo funcionan las partículas, la inercia, y los coeficientes de atracción.
2. **Funciones de benchmark** — Rastrigin, Ackley, Rosenbrock... se usan para probar algoritmos de optimización.
3. **Grid Search vs Random Search** — Estrategias para encontrar los mejores hiperparámetros.
4. **NumPy arrays** — Operaciones vectoriales (`x**2` sobre un array opera sobre todos los elementos a la vez).

---

## 9. Errores comunes

### Confusiones frecuentes en principiantes

1. **Confundir `best_v_local` con `best_v`**
   - `best_v_local` es el mejor valor dentro de UNA combinación.
   - `best_v` es el mejor valor de TODAS las combinaciones.
   - Son dos niveles de comparación distintos.

2. **No entender `1e100`**
   - No es código especial. Es solo un número enorme para que cualquier resultado real sea "menor".
   - Es como inicializar un marcador con `infinito` para que el primer jugador siempre sea el líder inicial.

3. **Asumir que `_` es una variable especial**
   - `for _ in range(5)` es solo un bucle. `_` es una variable normal que descartamos porque no la usamos.

4. **Pensar que `[-32] * 2` crea un número**
   - En Python, `lista * número` repite la lista: `[-32] * 2` = `[-32, -32]`, no `-64`.

### Errores al modificar el código

- **Cambiar `lb` o `ub` sin cambiar `dimensiones`** — Si subes a 5 dimensiones, `lb` y `ub` también deben tener 5 elementos.
- **Reducir `max_iters` a 1** — Los resultados serán muy ruidosos y el promedio no será representativo.
- **Agregar más opciones a `pso_config`** — El número de combinaciones crece exponencialmente. 5 opciones por parámetro = 5⁴ = 625 combinaciones × 5 repeticiones = 3125 ejecuciones del PSO.

---

## 10. Resumen final

Si tuvieras que explicárselo a alguien mañana, dirías esto:

> Este programa busca el punto mínimo de una función matemática llamada Rastrigin, que es famosa por ser difícil de resolver porque tiene muchas "trampas" (mínimos falsos).
>
> Para resolverlo usa el algoritmo PSO: lanza un enjambre de partículas virtuales que vuelan por el espacio de soluciones, se comunican entre sí y convergen hacia el mejor punto encontrado.
>
> El programa hace dos cosas:
> 1. Lo resuelve una vez con configuración por defecto.
> 2. Lo resuelve 256 veces (todas las combinaciones de 4 parámetros con 4 opciones cada uno), repitiendo cada combinación 5 veces para promediar y eliminar la aleatoriedad, y al final dice cuál configuración dio los mejores resultados.
>
> Es, básicamente, un experimento automático para encontrar los mejores ajustes del algoritmo PSO en este problema concreto.

---

*Código original: `alejandro_pso.py`*
