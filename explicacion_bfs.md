# Explicación de `bfs.py` — Algoritmo BFS para encontrar el camino más corto

> Guía pensada para principiantes técnicos. No se asume ningún conocimiento previo.

---

## 1. Explicación general

### ¿Qué problema resuelve?

Imagina que estás en una ciudad con un metro y quieres saber **cuál es la ruta más corta** entre dos estaciones. No te importa si hay varias rutas posibles — solo quieres la que tenga **menos paradas**.

Eso es exactamente lo que resuelve este código.

### ¿Qué hace de principio a fin?

1. Define un mapa del metro con 6 estaciones (A, B, C, D, E, F) y sus conexiones.
2. Implementa una función que, dado ese mapa, una estación de inicio y una de destino, encuentra el camino con menos paradas.
3. Ejecuta esa función desde A hasta F e imprime el resultado.

### ¿Cuál es su objetivo principal?

Encontrar el **camino más corto en número de paradas** entre dos puntos de un grafo (red de conexiones), usando el algoritmo llamado **BFS** (*Breadth-First Search* — Búsqueda en Anchura).

---

## 2. Flujo mental del programa

### Analogía: las ondas en el agua

Imagina que tiras una piedra en un estanque. Las ondas se expanden hacia afuera en círculos, tocando primero los puntos más cercanos y luego los más lejanos.

BFS funciona igual: **primero explora los vecinos más cercanos**, luego los vecinos de esos vecinos, y así sucesivamente. En cuanto encuentra el destino, para — porque sabe que es el camino más corto posible.

### Paso a paso

```
Entra:  un mapa del metro, una estación de inicio, una de destino
        │
        ▼
1. Coloca el nodo inicial en una cola de espera
2. Mira el primer nodo de la cola
3. ¿Es el destino? → Devuelve el camino. FIN.
4. Si no: añade sus vecinos no visitados a la cola
5. Repite desde el paso 2 hasta quedarse sin nodos
        │
        ▼
Sale:   una lista con el camino más corto, o None si no existe
```

---

## 3. Explicación por bloques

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

Es un **diccionario** de Python. Un diccionario es como una agenda de contactos: tienes un nombre (la clave) y le asocias información (el valor).

Aquí cada estación es una clave, y su valor es una lista de estaciones a las que está conectada directamente.

**¿Cómo se ve el mapa visualmente?**

```
A --- B --- C
|           |
D --- E --- F
```

- A conecta con B y D
- B conecta con A y C
- C conecta con B y F
- D conecta con A y E
- E conecta con D y F
- F conecta con C y E

Esto se llama **grafo** — un concepto de matemáticas que representa cosas conectadas entre sí.

> **Término técnico — Grafo:** Estructura formada por nodos (estaciones) y aristas (conexiones entre ellas).
> **Término técnico — Diccionario:** Estructura de datos que guarda pares clave-valor. En Python se escribe con `{}`.

---

### Bloque 2 — La función principal

```python
def bfs_shortest_path(graph, start, destiny):
```

Esto define una **función** llamada `bfs_shortest_path`. Una función es un bloque de código reutilizable que recibe datos (parámetros), hace algo con ellos y devuelve un resultado.

Recibe 3 parámetros:
| Parámetro | Qué es |
|-----------|--------|
| `graph`   | El mapa completo de conexiones |
| `start`   | La estación donde empiezas |
| `destiny` | La estación donde quieres llegar |

---

### Bloque 3 — Preparación inicial

```python
queue = [(start, [start])]
visited = set()
visited.add(start)
```

**Línea por línea:**

```python
queue = [(start, [start])]
```
Crea la **cola de espera**. Una cola funciona como una fila en el supermercado: el primero en entrar es el primero en salir.

Empieza con un solo elemento: una **tupla** (par de datos) que contiene:
- La estación actual (`start`)
- El camino recorrido hasta ahora (`[start]` — una lista con solo el inicio)

> **Término técnico — Cola (queue):** Estructura de datos donde el primero en entrar es el primero en salir (FIFO — First In, First Out).
> **Término técnico — Tupla:** Par (o conjunto) de valores agrupados. En Python se escribe con `()`. No se puede modificar una vez creada.

```python
visited = set()
```
Crea un **conjunto vacío** para registrar las estaciones ya visitadas. Un conjunto es como una lista, pero no permite duplicados y buscar en él es muy rápido.

> **Término técnico — Set (conjunto):** Colección de elementos únicos. En Python se escribe con `set()` o `{}`.

```python
visited.add(start)
```
Marca la estación inicial como ya visitada para no volver a ella.

---

### Bloque 4 — El bucle principal (el corazón del algoritmo)

```python
while queue:
    actual_node, path = queue.pop(0)
    if actual_node == destiny:
        return path
    for neighbour in graph[actual_node]:
        if neighbour not in visited:
            visited.add(neighbour)
            new_path = path + [neighbour]
            queue.append((neighbour, new_path))
return None
```

**Línea por línea:**

```python
while queue:
```
"Mientras haya elementos en la cola, sigue ejecutando." Si la cola se vacía sin haber encontrado el destino, el bucle termina.

```python
actual_node, path = queue.pop(0)
```
Saca el primer elemento de la cola. `pop(0)` elimina y devuelve el elemento en la posición 0 (el primero). Luego **desempaqueta** la tupla: `actual_node` recibe la estación, `path` recibe el camino.

> **Término técnico — Desempaquetar (unpacking):** Asignar los elementos de una tupla a variables individuales en una sola línea.

```python
if actual_node == destiny:
    return path
```
Si la estación actual es el destino, devuelve el camino. ¡Encontramos la ruta más corta!

```python
for neighbour in graph[actual_node]:
```
Recorre todos los vecinos de la estación actual. `graph[actual_node]` devuelve la lista de conexiones de esa estación.

```python
if neighbour not in visited:
    visited.add(neighbour)
    new_path = path + [neighbour]
    queue.append((neighbour, new_path))
```
Si el vecino no ha sido visitado aún:
1. Lo marca como visitado.
2. Crea el nuevo camino añadiendo este vecino al camino actual.
3. Lo añade a la cola para explorarlo después.

```python
return None
```
Si el bucle termina sin haber encontrado el destino, devuelve `None` (equivalente a "no encontré nada").

---

### Bloque 5 — El punto de entrada

```python
if __name__ == "__main__":
    start = "A"
    destiny = "F"
    path = bfs_shortest_path(metro, start, destiny)

    if path:
        print("The shortest path from " + start + " to " + destiny + ":")
        print("Number of stops " + (len(path) - 1))
    else:
        print("No path exists")
```

> **Término técnico — `if __name__ == "__main__"`:** Condición especial de Python. Significa "ejecuta este código solo si estás corriendo este archivo directamente" (no si lo importas desde otro archivo).

- Define inicio en `"A"` y destino en `"F"`.
- Llama a la función y guarda el resultado en `path`.
- Si encontró un camino, lo imprime junto al número de paradas (`len(path) - 1` porque el inicio no cuenta como parada).
- Si no encontró camino, imprime un mensaje de error.

> **Nota:** Hay un **bug** en la línea del print:
> ```python
> print("Number of stops " + (len(path) -1 ))
> ```
> `len(path)` devuelve un número entero, y no puedes concatenar un número con texto usando `+` directamente en Python. Debería ser:
> ```python
> print("Number of stops " + str(len(path) - 1))
> ```

---

## 4. Sintaxis y librerías

Este código **no usa librerías externas** — todo es Python puro. Las estructuras usadas son:

| Elemento | Qué es | Por qué se usa aquí |
|----------|--------|----------------------|
| `dict` (`{}`) | Diccionario | Representa el grafo: cada nodo apunta a sus vecinos |
| `list` (`[]`) | Lista | Guarda el camino recorrido |
| `set()` | Conjunto | Guarda nodos visitados; buscar en él es O(1) — instantáneo |
| `tuple` (`()`) | Tupla | Agrupa nodo + camino en un solo elemento de la cola |
| `while` | Bucle | Repite mientras haya nodos por explorar |
| `for` | Bucle | Itera sobre los vecinos de un nodo |
| `def` | Define función | Encapsula la lógica del algoritmo |
| `return` | Devuelve valor | Entrega el resultado al código que llamó la función |
| `.pop(0)` | Método de lista | Elimina y devuelve el primer elemento (comportamiento de cola) |
| `.add()` | Método de set | Agrega un elemento al conjunto |
| `.append()` | Método de lista | Agrega un elemento al final de la lista |

---

## 5. Lógica interna

### ¿Por qué BFS garantiza el camino más corto?

BFS explora los nodos **por niveles de distancia** al nodo inicial:
- Primero explora los nodos a distancia 1 (vecinos directos).
- Luego los de distancia 2 (vecinos de vecinos).
- Y así sucesivamente.

Esto significa que **cuando encuentra el destino por primera vez, lo hace por el camino más corto**. Si hubiera una ruta más corta, BFS ya la habría encontrado antes.

### ¿Por qué se usa un `set` para `visited` y no una lista?

Porque buscar si un elemento está en un `set` es **mucho más rápido** que en una lista. En una lista, Python revisa elemento por elemento. En un set, lo hace casi instantáneamente. Para grafos grandes, esta diferencia es enorme.

### ¿Por qué se guarda el camino en cada elemento de la cola?

Porque cuando se llega al destino, necesitas saber exactamente qué ruta tomaste. Al guardar el camino junto con cada nodo, no tienes que "reconstruirlo" al final — ya está ahí.

---

## 6. Estado interno y datos

Simulación de la ejecución desde A hasta F:

### Estado inicial
```
Cola:    [(A, [A])]
Visitados: {A}
```

### Iteración 1 — Procesa A
```
Saca:    (A, [A])
Vecinos de A: B, D
Cola:    [(B, [A,B]), (D, [A,D])]
Visitados: {A, B, D}
```

### Iteración 2 — Procesa B
```
Saca:    (B, [A,B])
Vecinos de B: A (ya visitado), C
Cola:    [(D, [A,D]), (C, [A,B,C])]
Visitados: {A, B, D, C}
```

### Iteración 3 — Procesa D
```
Saca:    (D, [A,D])
Vecinos de D: A (ya visitado), E
Cola:    [(C, [A,B,C]), (E, [A,D,E])]
Visitados: {A, B, D, C, E}
```

### Iteración 4 — Procesa C
```
Saca:    (C, [A,B,C])
Vecinos de C: B (ya visitado), F
Cola:    [(E, [A,D,E]), (F, [A,B,C,F])]
Visitados: {A, B, D, C, E, F}
```

### Iteración 5 — Procesa E
```
Saca:    (E, [A,D,E])
Vecinos de E: D (ya visitado), F (ya visitado)
Cola:    [(F, [A,B,C,F])]
Visitados: {A, B, D, C, E, F}
```

### Iteración 6 — Procesa F → ¡DESTINO ENCONTRADO!
```
Saca:    (F, [A,B,C,F])
F == destiny → return [A, B, C, F]
```

**Resultado: A → B → C → F (3 paradas)**

> Nota: también existe la ruta A → D → E → F (3 paradas). BFS encontró la primera porque B fue añadido antes que D al explorar A.

---

## 7. Traducción humana

### La función en pseudocódigo

```
FUNCIÓN camino_más_corto(mapa, inicio, destino):
    
    CREAR lista_de_espera con el nodo inicial y su camino
    CREAR conjunto de nodos ya visitados (empieza con el inicial)
    
    MIENTRAS haya nodos en lista_de_espera:
        TOMAR el primer nodo de la lista_de_espera
        
        SI es el destino:
            DEVOLVER el camino → hemos terminado
        
        PARA CADA vecino del nodo actual:
            SI el vecino no ha sido visitado:
                MARCARLO como visitado
                CREAR nuevo camino = camino actual + este vecino
                AÑADIR (vecino, nuevo camino) a lista_de_espera
    
    DEVOLVER nada → no existe camino
```

### Expresión difícil traducida

```python
actual_node, path = queue.pop(0)
```
En lenguaje humano: *"Saca el primer elemento de la cola. Ese elemento es una pareja (nodo, camino). Asigna cada parte a su propia variable."*

---

## 8. Señala lo importante

### Partes críticas (no te las saltes)

- **La cola (`queue`)**: Es el núcleo del algoritmo. Si usaras una pila (stack) en lugar de una cola, el algoritmo sería diferente (DFS) y no garantizaría el camino más corto.
- **El conjunto `visited`**: Sin él, el algoritmo entraría en bucles infinitos visitando los mismos nodos una y otra vez.
- **Guardar el camino en cada tupla**: Sin esto, al llegar al destino no sabrías cómo llegaste.

### Partes que puedes ignorar al principio

- `if __name__ == "__main__"` — es una buena práctica, pero el algoritmo funciona igual sin esa condición.
- El docstring (el texto entre `"""`) — es documentación, no afecta la ejecución.

### Conceptos que deberías estudiar aparte

1. **Grafos y árboles** — qué son y cómo se representan.
2. **Estructuras de datos**: listas, diccionarios, conjuntos, colas, pilas.
3. **Complejidad algorítmica** — qué significa O(1), O(n), O(V+E).
4. **Recursión** — muchos algoritmos de grafos se escriben de forma recursiva.
5. **DFS (Depth-First Search)** — el algoritmo "hermano" de BFS.

---

## 9. Errores comunes

### Error 1 — Olvidar marcar como visitado al añadir a la cola

Si marcas un nodo como visitado solo cuando lo procesas (en lugar de cuando lo añades), el mismo nodo puede ser añadido varias veces a la cola antes de ser procesado. Esto causa trabajo duplicado y puede crear caminos incorrectos.

### Error 2 — Usar una pila en lugar de una cola

Si cambias `queue.pop(0)` por `queue.pop()` (sin el 0), estás sacando el **último** elemento en lugar del primero. Eso convierte BFS en DFS — un algoritmo diferente que no garantiza el camino más corto.

### Error 3 — Modificar la lista `path` directamente

```python
# MAL — esto modifica el camino de todos los que comparten la referencia
path.append(neighbour)

# BIEN — esto crea una nueva lista
new_path = path + [neighbour]
```

### Error 4 — Concatenar int con str (el bug del código original)

```python
# FALLA
print("Number of stops " + (len(path) - 1))

# FUNCIONA
print("Number of stops " + str(len(path) - 1))
# O mejor aún:
print(f"Number of stops {len(path) - 1}")
```

---

## 10. Resumen final

### Si tuvieras que explicárselo a alguien mañana:

> "Este programa encuentra la ruta con menos paradas entre dos estaciones de un metro.
>
> El metro está representado como un diccionario donde cada estación conoce a sus vecinas.
>
> El algoritmo funciona como las ondas en el agua: primero mira los vecinos más cercanos, luego los de esos vecinos, y así hasta llegar al destino. Cuando llega, sabe que encontró el camino más corto porque nunca se saltó ningún nivel de distancia.
>
> Para no dar vueltas en círculos, guarda registro de qué estaciones ya exploró. Y para saber cómo llegó al destino, arrastra el camino recorrido junto con cada nodo que explora."

---

*Código analizado: `bfs.py` — BFS (Breadth-First Search) para camino más corto en un grafo.*
