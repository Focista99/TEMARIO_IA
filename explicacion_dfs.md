# Explicación de `dfs.py` — Guía para principiantes

> Explicación escrita como si fuera un ingeniero senior enseñando a alguien que está empezando.
> Sigue el orden propuesto: visión general primero, profundidad después.

---

## 1. Explicación general

### ¿Qué problema resuelve?

Imagina que estás en el metro y quieres ir de la estación **A** a la estación **F**.
Hay varias rutas posibles. Este programa **encuentra el camino más corto** entre dos estaciones de una red de metro.

### ¿Qué hace de principio a fin?

1. Define un mapa del metro (qué estaciones están conectadas entre sí).
2. Lanza un algoritmo llamado **DFS** (explicado abajo) para explorar todos los caminos posibles.
3. De todos los caminos encontrados, guarda el más corto.
4. Imprime el resultado en pantalla.

### ¿Cuál es su objetivo principal?

Encontrar la ruta con **menos paradas** entre dos estaciones de metro usando el algoritmo **DFS (Depth-First Search)**, que en español significa "Búsqueda en Profundidad".

---

## 2. Flujo mental del programa

Piénsalo como explorar un laberinto con lápiz y papel:

1. **Entras** por la estación de inicio (A).
2. **Vas anotando** por dónde pasas en una lista (el camino).
3. Cuando llegas al destino (F), **apuntas ese camino**.
4. Retrocedes y pruebas otro camino.
5. Al final, te quedas con el camino **más corto** de todos los que encontraste.

```
Qué entra:    un grafo (el mapa), una estación de inicio, una estación de destino
Qué hace:     explora todos los caminos posibles sin repetir estaciones
Qué devuelve: el camino más corto encontrado (lista de estaciones)
```

---

## 3. Explicación por bloques

El código tiene **3 bloques principales**:

---

### Bloque 1 — El mapa del metro

```python
metro = {
    'A': ['B', 'D'],
    'B': ['A', 'C'],
    'C': ['B', 'F'],
    'D': ['A', 'E'],
    'E': ['D', 'F'],
    'F': ['C', 'E']
}
```

**¿Qué es esto?**
Es un **diccionario** en Python. Un diccionario es como una agenda telefónica: cada nombre (clave) tiene asociado un valor.

Aquí, cada estación es una clave, y su valor es una lista de estaciones vecinas (con las que está directamente conectada).

**Ejemplo concreto:**
- `'A': ['B', 'D']` significa: desde la estación A puedes ir a B o a D.
- `'F': ['C', 'E']` significa: desde F puedes ir a C o a E.

Visualmente, la red se ve así:

```
A --- B --- C
|           |
D --- E --- F
```

Esto se llama **grafo** (término técnico).
> **Grafo**: una estructura de datos formada por nodos (estaciones) y aristas (conexiones entre ellas).

---

### Bloque 2 — La función DFS

```python
def dfs_shortest_path(graph, start, destiny): 
    stack = [(start, [start], {start})]
    best_path = None 
    while stack: 
        actual_node, path, visited = stack.pop()
        if actual_node == destiny: 
            if best_path is None or len(path) < len(best_path):
                best_path = path
            continue
        for neighbour in graph[actual_node]:
            if neighbour not in visited: 
                new_visited = visited | {neighbour}
                new_path = path + [neighbour]
                stack.append((neighbour, new_path, new_visited))
    return best_path
```

Este es el núcleo del programa. Se explica línea por línea en la sección 3 de abajo.

---

### Bloque 3 — El punto de entrada

```python
if __name__ == "__main__": 
    start = "A"
    destiny = "F"
    path = dfs_shortest_path(metro, start, destiny)
    if path:
        print(f"Shortest path from {start} to {destiny}: {' -> '.join(path)}")
        print(f"Number of stops: {len(path) -1} ")
    else: 
        print("No path found")
```

Aquí el programa **arranca**: define de dónde a dónde queremos ir, llama a la función, y muestra el resultado.

---

## 3b. Línea por línea — Función DFS

```python
def dfs_shortest_path(graph, start, destiny):
```
Declara una función llamada `dfs_shortest_path` que recibe tres cosas:
- `graph`: el mapa del metro (diccionario).
- `start`: la estación de inicio (ej. `"A"`).
- `destiny`: la estación de destino (ej. `"F"`).

---

```python
stack = [(start, [start], {start})]
```
Crea una **pila** (en inglés, *stack*).
> **Pila**: como una pila de platos. Siempre agregas y sacas por arriba.

La pila empieza con **un solo elemento** que es una **tupla** (grupo de tres cosas):
- `start`: el nodo actual (dónde estamos ahora).
- `[start]`: el camino recorrido hasta ahora (lista).
- `{start}`: el conjunto de estaciones ya visitadas (para no repetir).

**Ejemplo concreto:** Si `start = "A"`, la pila comienza así:
```
stack = [("A", ["A"], {"A"})]
```

---

```python
best_path = None 
```
Variable donde guardaremos el mejor camino encontrado. Empieza vacía (`None`).

---

```python
while stack:
```
Bucle que se repite **mientras haya elementos en la pila**. Es decir, mientras haya caminos por explorar.

---

```python
actual_node, path, visited = stack.pop()
```
Saca el último elemento de la pila y lo desempaqueta en tres variables:
- `actual_node`: dónde estamos ahora.
- `path`: el camino recorrido hasta aquí.
- `visited`: las estaciones ya visitadas.

> **Desempaquetar**: asignar varios valores a la vez desde una tupla.

---

```python
if actual_node == destiny:
```
¿Hemos llegado al destino?

---

```python
    if best_path is None or len(path) < len(best_path):
        best_path = path
    continue
```
Si llegamos al destino, comprobamos si este camino es más corto que el mejor que teníamos.
- `len(path)`: longitud del camino actual (número de estaciones).
- Si es más corto (o es el primero), lo guardamos como `best_path`.
- `continue`: saltamos al siguiente ciclo del bucle sin seguir explorando desde el destino.

---

```python
for neighbour in graph[actual_node]:
```
Para cada estación vecina de donde estamos ahora.

---

```python
    if neighbour not in visited:
```
Solo si esa estación **no la hemos visitado** en este camino (para no dar vueltas en círculos).

---

```python
        new_visited = visited | {neighbour}
```
Crea un nuevo conjunto de visitados añadiendo el vecino.
> El operador `|` entre conjuntos significa **unión** (combinar los dos conjuntos).

---

```python
        new_path = path + [neighbour]
```
Crea una nueva lista del camino, añadiendo el vecino al final.

---

```python
        stack.append((neighbour, new_path, new_visited))
```
Añade a la pila el nuevo estado: desde el vecino, con el nuevo camino y las nuevas visitas.

---

```python
return best_path
```
Devuelve el camino más corto encontrado (o `None` si no existe ninguno).

---

## 4. Sintaxis y librerías

### No hay librerías externas
Este programa **no importa ninguna librería**. Todo lo que usa viene incluido en Python por defecto.

### Conceptos de sintaxis que pueden confundir

| Sintaxis | Qué es | Ejemplo |
|---|---|---|
| `{}` con `:` | Diccionario (clave: valor) | `{'A': ['B', 'D']}` |
| `{}` sin `:` | Conjunto (set, valores únicos) | `{'A', 'B'}` |
| `[]` | Lista (valores en orden) | `['A', 'B', 'C']` |
| `()` | Tupla (grupo inmutable) | `('A', ['A'], {'A'})` |
| `\|` entre sets | Unión de conjuntos | `{'A'} \| {'B'}` → `{'A', 'B'}` |
| `f"..."` | f-string: texto con variables | `f"Hola {nombre}"` |
| `stack.pop()` | Saca y devuelve el último elemento de una lista | — |
| `stack.append(x)` | Añade `x` al final de una lista | — |
| `if __name__ == "__main__"` | Solo se ejecuta si corres este archivo directamente | — |

---

### ¿Por qué se usa un `set` (`{}`) para `visited`?

Un **conjunto** (set) permite comprobar si un elemento está dentro de él de forma **muy rápida**, más que una lista.

```python
# Con lista (más lento):
if 'A' in ['A', 'B', 'C']:  # recorre uno a uno

# Con conjunto (más rápido):
if 'A' in {'A', 'B', 'C'}  # búsqueda directa
```

---

## 5. Lógica interna

### ¿Por qué DFS y no otro algoritmo?

DFS (Búsqueda en Profundidad) explora **un camino completo antes de probar otro**. Es como ir siempre recto en un laberinto hasta topar con una pared, y solo entonces volver atrás.

**¿Por qué se usa una pila?**
La pila es la estructura natural del DFS. Al sacar siempre el último elemento añadido, el algoritmo "profundiza" en el camino más reciente antes de probar otros.

> **Importante**: DFS **no garantiza** encontrar el camino más corto en un grafo general. Este código lo resuelve explorando **todos** los caminos posibles y guardando el más corto. Esto lo hace correcto pero no el algoritmo más eficiente para este objetivo (para eso existiría BFS o Dijkstra).

### Patrón clave: estado inmutable por camino

Cada elemento en la pila tiene **su propio** `path` y `visited`. Esto es crucial: si compartiéramos el mismo objeto entre caminos, modificar uno afectaría a los otros.

---

## 6. Estado interno y datos

Simulemos la ejecución desde A hasta F:

| Paso | Pila (simplificada) | Nodo actual | Camino | Mejor camino |
|------|---------------------|-------------|--------|--------------|
| 0 | `[("A", ["A"], {"A"})]` | — | — | None |
| 1 | `[("B",...), ("D",...)]` | A | ["A"] | None |
| 2 | `[("B",...), ("A",...), ("E",...)]` | D | ["A","D"] | None |
| 3 | ... | E | ["A","D","E"] | None |
| 4 | ... | F | ["A","D","E","F"] | ["A","D","E","F"] |
| ... | sigue explorando | ... | ... | se actualiza si encuentra uno más corto |
| final | vacía | — | — | ["A","B","C","F"] (4 nodos, 3 paradas) |

El camino final impreso es: `A -> B -> C -> F` con 3 paradas.

---

## 7. Traducción humana

### La función en pseudocódigo

```
FUNCIÓN encontrar_camino_más_corto(mapa, inicio, destino):
  
  pila = [(inicio, camino=[inicio], visitados={inicio})]
  mejor_camino = ninguno

  MIENTRAS la pila no esté vacía:
    saca el último elemento de la pila → (estación_actual, camino, visitados)

    SI estación_actual ES el destino:
      SI este camino es más corto que el mejor guardado:
        guarda este camino como el mejor
      pasa al siguiente elemento

    PARA CADA vecino de estación_actual en el mapa:
      SI el vecino no fue visitado en este camino:
        nuevo_camino = camino + [vecino]
        nuevos_visitados = visitados + {vecino}
        añade (vecino, nuevo_camino, nuevos_visitados) a la pila

  DEVUELVE el mejor camino
```

---

### El bloque `if __name__ == "__main__"` en lenguaje humano

```
Si estoy ejecutando este archivo directamente (no importándolo desde otro):
  - define inicio = "A" y destino = "F"
  - llama a la función y guarda el resultado
  - si encontró un camino, imprímelo
  - si no, di que no hay camino
```

---

## 8. Señala lo importante

### Lo crítico (no ignores esto)
- La **pila** (`stack`) y cómo funciona el `pop()` — es el motor del algoritmo.
- El hecho de que cada camino tiene **su propio conjunto de visitados** — evita bucles infinitos.
- La comparación `len(path) < len(best_path)` — así se elige el más corto.

### Lo que puedes ignorar al principio
- La línea `if __name__ == "__main__"` — solo es un patrón de buena práctica, no afecta la lógica.
- Los `f-strings` en los `print` — son solo formato visual.

### Conceptos que deberías aprender aparte
1. **Grafos**: qué son, cómo se representan.
2. **Pilas y colas**: estructuras de datos fundamentales.
3. **DFS vs BFS**: dos formas de explorar grafos, cuándo usar cada una.
4. **Sets en Python**: cuándo y por qué usarlos en lugar de listas.

---

## 9. Errores comunes

### Error 1 — Olvidar que DFS no siempre da el camino más corto
DFS sin modificaciones puede devolver el primer camino que encuentra, no el más corto. Este código lo soluciona explorando **todo** y comparando. Si modificas el código para que pare al primer destino encontrado, puede dar resultados incorrectos.

### Error 2 — Compartir el conjunto `visited` entre ramas
Si haces `new_visited = visited` en vez de `visited | {neighbour}`, estarías **modificando el mismo objeto**, contaminando otros caminos en la pila.

### Error 3 — Confundir `{}` como diccionario vacío vs conjunto vacío
```python
d = {}       # esto es un diccionario vacío
s = set()    # esto es un conjunto vacío
```
Nunca uses `{}` para crear un conjunto vacío.

### Error 4 — Modificar el grafo mientras se itera
Si dentro del bucle cambias `graph`, el comportamiento será impredecible.

---

## 10. Resumen final

**Si tuvieras que explicárselo a alguien mañana, diría esto:**

> "Este programa representa una red de metro como un mapa de conexiones entre estaciones. Luego usa un algoritmo llamado DFS para explorar todos los caminos posibles desde la estación A hasta la F, sin repetir estaciones en el mismo camino. Al final, devuelve el camino que pasa por menos estaciones. La clave del algoritmo es una pila: siempre explora primero el camino más reciente, yendo 'en profundidad' antes de probar alternativas."

---

**Diagrama final del grafo:**

```
    A ---- B ---- C
    |             |
    D ---- E ---- F

Camino más corto de A a F:
A -> B -> C -> F  (3 paradas)
```

---

*Generado como guía de aprendizaje para `dfs.py`.*
