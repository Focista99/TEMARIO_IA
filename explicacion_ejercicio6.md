# Explicación de `ejercicio6.py` — Simulación de Cola en un Aeropuerto

---

## 1. Explicación general

### ¿Qué problema resuelve?

Imagina que estás en un aeropuerto. Hay 4 mostradores de facturación (check-in) y los pasajeros llegan de forma aleatoria. La pregunta es:

> **¿Cuánto tiempo espera de media un pasajero antes de ser atendido?**

Este código responde a esa pregunta **simulando** lo que ocurriría durante 6 horas (360 minutos) en ese aeropuerto, sin necesitar un aeropuerto real.

### ¿Qué hace de principio a fin?

1. Configura un aeropuerto virtual con 4 mostradores.
2. Hace que los pasajeros lleguen en momentos aleatorios.
3. Cada pasajero espera si todos los mostradores están ocupados.
4. Cuando le toca, es atendido durante un tiempo aleatorio (entre 8 y 14 minutos).
5. Al final, calcula y muestra estadísticas: cuántos llegaron, cuántos fueron atendidos, y cuánto esperaron.

### Objetivo principal

Es una **simulación de eventos discretos** — una técnica usada en ingeniería para modelar sistemas donde cosas ocurren en momentos concretos (llegadas, atenciones, salidas). Se usa en logística, hospitales, bancos, aeropuertos, etc.

---

## 2. Flujo mental del programa

Piénsalo como una película acelerada de un aeropuerto:

```
[INICIO]
  │
  ├─ Preparar el "mundo virtual" (semilla aleatoria, mostradores, contadores)
  │
  ├─ Arrancar el generador de llegadas
  │     │
  │     └─ Cada X minutos (aleatorio), llega un pasajero nuevo
  │           │
  │           └─ El pasajero intenta ir a un mostrador
  │                 ├─ Si hay libre → lo atienden directamente
  │                 └─ Si no hay libre → espera en cola
  │                       └─ Cuando le toca → lo atienden 8-14 min
  │
  ├─ La simulación avanza hasta el minuto 360
  │
  └─ Se calculan y muestran estadísticas
[FIN]
```

**Qué entra:** nada del usuario (todo está predefinido en las constantes).  
**Qué transforma:** tiempo virtual, llegadas aleatorias, colas de espera.  
**Qué devuelve:** estadísticas impresas en pantalla.

---

## 3. Explicación por bloques

El código se divide en 4 bloques claramente:

| Bloque | Líneas | Qué hace |
|--------|--------|----------|
| Importaciones y constantes | 1–9 | Define las librerías y los parámetros de la simulación |
| Función `passenger` | 11–34 | Simula la vida de un pasajero en el aeropuerto |
| Función `arrival_generator` | 36–55 | Genera pasajeros nuevos continuamente |
| Bloque principal `__main__` | 57–77 | Arranca y ejecuta todo, luego muestra resultados |

---

### BLOQUE 1 — Importaciones y constantes (líneas 1–9)

```python
import simpy
import numpy as np

number_counters = 4
arrival_average = 3
service_min = 8
service_max = 14
sim_duration = 360
random_seed = 67
```

**Qué hace:** define el "escenario" de la simulación.

#### Línea por línea:

- `import simpy` — Carga la librería de simulación (explicada en la sección 4).
- `import numpy as np` — Carga la librería de matemáticas/números aleatorios. El `as np` es un alias: en lugar de escribir `numpy.algo`, escribirás `np.algo`. Solo comodidad.
- `number_counters = 4` — El aeropuerto tiene 4 mostradores.
- `arrival_average = 3` — En media, llega un pasajero cada 3 minutos.
- `service_min = 8` — Lo mínimo que tarda un mostrador en atender a alguien: 8 minutos.
- `service_max = 14` — Lo máximo: 14 minutos.
- `sim_duration = 360` — La simulación dura 360 minutos (6 horas).
- `random_seed = 67` — Un número que "fija" la aleatoriedad. Explicado en la sección 4.

---

### BLOQUE 2 — Función `passenger` (líneas 11–34)

```python
def passenger(env, name, counters, stats):
    arrival_time = env.now
    with counters.request() as req:
        yield req

        wait_time = env.now - arrival_time
        service_time = np.random.uniform(service_min, service_max)
        yield env.timeout(service_time)

        total_time = env.now - arrival_time
        stats["wait_time"].append(wait_time)
        stats["total_times"].append(total_time)
        stats["served"] += 1
```

**Qué hace:** representa la experiencia completa de un pasajero desde que llega hasta que termina de ser atendido.

#### Línea por línea:

- `arrival_time = env.now` — Guarda el instante de llegada del pasajero (en minutos virtuales).
- `with counters.request() as req:` — El pasajero pide turno en un mostrador. Si hay uno libre, lo ocupa. Si no, espera. El `with` garantiza que al terminar, el mostrador quede libre.
- `yield req` — Aquí el pasajero **pausa** y espera hasta que le asignen un mostrador. `yield` es la clave de los generadores (explicado en sección 4).
- `wait_time = env.now - arrival_time` — Una vez atendido, calcula cuánto esperó.
- `service_time = np.random.uniform(service_min, service_max)` — Elige aleatoriamente cuánto tardará la atención (entre 8 y 14 minutos, con igual probabilidad para cualquier valor).
- `yield env.timeout(service_time)` — El programa "espera" ese tiempo virtual (la atención ocurre).
- `total_time = env.now - arrival_time` — Calcula el tiempo total desde llegada hasta fin de atención.
- `stats["wait_time"].append(wait_time)` — Guarda el tiempo de espera en la lista de estadísticas.
- `stats["total_times"].append(total_time)` — Guarda el tiempo total.
- `stats["served"] += 1` — Incrementa el contador de pasajeros atendidos.

---

### BLOQUE 3 — Función `arrival_generator` (líneas 36–55)

```python
def arrival_generator(env, counters, stats):
    passenger_id = 0
    while True:
        inter_arrival = np.random.exponential(arrival_average)
        yield env.timeout(inter_arrival)

        if env.now < sim_duration:
            passenger_id += 1
            stats["arrived"] += 1
            env.process(passenger(env, passenger_id, counters, stats))
```

**Qué hace:** es como un "reloj de llegadas". Genera un pasajero nuevo cada cierto tiempo aleatorio, indefinidamente, hasta que se acaba la simulación.

#### Línea por línea:

- `passenger_id = 0` — Contador para numerar a los pasajeros (1, 2, 3...).
- `while True:` — Bucle infinito. Simpy lo controla; no es un error.
- `inter_arrival = np.random.exponential(arrival_average)` — Calcula cuántos minutos pasarán hasta el próximo pasajero. Usa la **distribución exponencial** (explicada en sección 5).
- `yield env.timeout(inter_arrival)` — Pausa el generador ese tiempo virtual.
- `if env.now < sim_duration:` — Solo crea pasajeros si aún estamos dentro del tiempo de simulación.
- `passenger_id += 1` — Asigna un número único al nuevo pasajero.
- `stats["arrived"] += 1` — Registra que llegó un pasajero más.
- `env.process(passenger(...))` — Lanza el proceso del pasajero dentro de SimPy (como crear un hilo de ejecución virtual).

---

### BLOQUE 4 — Bloque principal (líneas 57–77)

```python
if __name__ == "__main__":
    np.random.seed(random_seed)
    env = simpy.Environment()
    counters = simpy.Resource(env, capacity=number_counters)
    stats = {"arrived": 0, "served": 0, "wait_time": [], "total_times": []}
    env.process(arrival_generator(env, counters, stats))
    env.run(until=sim_duration)

    avg_wait = np.mean(stats["wait_time"])
    avg_total = np.mean(stats["total_times"])

    print("Airport check-in simulation results: ")
    print(f"Passenger arrived: {stats['arrived']}")
    print(f"Passenger fully served: {stats['served']}")
    print(f"Avg waiting time: {avg_wait:.2f}, min")
    print(f"Avg total time: {avg_total:.2f}, min")
```

**Qué hace:** monta el escenario, ejecuta la simulación y muestra los resultados.

#### Línea por línea:

- `if __name__ == "__main__":` — "Ejecuta esto solo si el archivo se ejecuta directamente, no si se importa desde otro archivo." Es una buena práctica estándar en Python.
- `np.random.seed(random_seed)` — Fija la semilla aleatoria para que los resultados sean reproducibles.
- `env = simpy.Environment()` — Crea el "mundo virtual" donde transcurre el tiempo simulado.
- `counters = simpy.Resource(env, capacity=number_counters)` — Crea los 4 mostradores como un recurso compartido.
- `stats = {...}` — Diccionario que acumulará estadísticas durante la simulación.
- `env.process(arrival_generator(...))` — Registra el generador de llegadas como el proceso principal.
- `env.run(until=sim_duration)` — Ejecuta la simulación hasta el minuto 360.
- `avg_wait = np.mean(stats["wait_time"])` — Calcula la media de todos los tiempos de espera.
- `avg_total = np.mean(stats["total_times"])` — Calcula la media del tiempo total por pasajero.
- Las líneas `print(...)` muestran los resultados con formato.

---

## 4. Sintaxis y librerías

### `simpy` — La librería de simulación

**¿Qué es?** SimPy (Simulation Python) es una librería para simular sistemas donde los eventos ocurren en el tiempo: colas de espera, fábricas, redes, hospitales.

**¿Por qué se usa aquí?** Porque necesitamos que múltiples pasajeros "vivan" al mismo tiempo (algunos esperando, otros siendo atendidos) sin complicarnos con hilos de ejecución reales.

**Alternativa:** escribirlo a mano con listas y bucles sería posible pero muy complejo. SimPy lo simplifica enormemente.

---

### `numpy` (alias `np`) — Matemáticas y números aleatorios

**¿Qué es?** NumPy es la librería estándar de Python para cálculo numérico y arrays.

**¿Por qué se usa aquí?**
- `np.random.exponential(...)` — Para generar tiempos de llegada con distribución exponencial.
- `np.random.uniform(...)` — Para generar tiempos de servicio uniformes.
- `np.mean(...)` — Para calcular la media aritmética.

**Alternativa:** el módulo `random` de Python estándar también puede generar números aleatorios, pero NumPy es más potente y habitual en simulaciones.

---

### `yield` — La palabra clave que puede confundir más

**¿Qué es?** `yield` convierte una función en un **generador**. En lugar de devolver un valor y terminar, el generador *pausa* su ejecución y la retoma después.

**Analogía:** piensa en un camarero que anota tu pedido (`yield req`), va a la cocina, espera que esté listo, vuelve y te lo sirve. No está "muerto" mientras espera — está pausado.

En SimPy, `yield` le dice al simulador: *"espera hasta que esto ocurra, luego continúa"*.

```python
yield req           # "espera hasta tener un mostrador libre"
yield env.timeout() # "espera X minutos de tiempo virtual"
```

---

### `with ... as ...:` — El gestor de contexto

**¿Qué es?** Una forma de Python de asegurarse de que algo se "limpie" automáticamente al terminar.

```python
with counters.request() as req:
    # ... el mostrador está ocupado aquí
# al salir del `with`, el mostrador se libera automáticamente
```

**Analogía:** como alquilar una taquilla en el aeropuerto. Abres, usas, cierras. Si te olvidas de cerrar, Python lo hace por ti.

---

### `f"texto {variable}"` — F-strings

Son cadenas de texto que permiten insertar variables directamente:

```python
print(f"Avg waiting time: {avg_wait:.2f}, min")
```

- `{avg_wait}` inserta el valor de la variable.
- `:.2f` significa "muéstralo con 2 decimales" (`f` de float).

---

### `np.random.seed(random_seed)` — La semilla aleatoria

**¿Qué es?** Los ordenadores no generan números *realmente* aleatorios — los calculan a partir de un punto de partida llamado **semilla**. Si la semilla es la misma, los números "aleatorios" serán siempre los mismos.

**¿Por qué se usa?** Para que la simulación sea **reproducible**: si ejecutas el código hoy y mañana, obtienes los mismos resultados. Útil para depurar y comparar.

---

## 5. Lógica interna

### ¿Por qué distribución exponencial para las llegadas?

```python
inter_arrival = np.random.exponential(arrival_average)
```

La distribución exponencial modela el tiempo entre eventos que ocurren de forma aleatoria e independiente. Es el modelo matemático estándar para llegadas en colas (tiendas, bancos, aeropuertos). Si en media llega 1 pasajero cada 3 minutos, no llegan exactamente cada 3 — a veces llegan 2 en 1 minuto, a veces pasan 8 minutos sin nadie.

### ¿Por qué distribución uniforme para el servicio?

```python
service_time = np.random.uniform(service_min, service_max)
```

La distribución uniforme significa que cualquier valor entre 8 y 14 minutos es igualmente probable. Es una aproximación simple cuando no se sabe cómo se distribuye exactamente el tiempo de servicio real.

### ¿Por qué `while True` en el generador?

SimPy controla el tiempo virtual. Cuando `env.run(until=360)` termina, corta todos los procesos activos. El `while True` no es un bucle infinito que "cuelga" el programa — SimPy lo detiene cuando corresponde.

### El patrón de estadísticas con diccionario

```python
stats = {"arrived": 0, "served": 0, "wait_time": [], "total_times": []}
```

Se pasa este diccionario a todas las funciones para que lo vayan rellenando. Es un patrón simple de **estado compartido** — todas las partes del programa escriben en el mismo objeto.

---

## 6. Estado interno y datos

Así cambian las variables importantes durante la ejecución (ejemplo simplificado con 3 pasajeros):

| Minuto | Evento | `arrived` | `served` | `wait_time` | `total_times` |
|--------|--------|-----------|----------|-------------|---------------|
| 0 | Inicio | 0 | 0 | [] | [] |
| 2.1 | Llega pasajero 1 | 1 | 0 | [] | [] |
| 2.1 | Pasajero 1 ocupa mostrador libre | 1 | 0 | [] | [] |
| 5.4 | Llega pasajero 2 | 2 | 0 | [] | [] |
| 5.4 | Pasajero 2 ocupa otro mostrador | 2 | 0 | [] | [] |
| 13.4 | Pasajero 1 termina (tardó 11.3 min) | 2 | 1 | [0.0] | [11.3] |
| 18.7 | Pasajero 2 termina (tardó 13.3 min) | 2 | 2 | [0.0, 0.0] | [11.3, 13.3] |
| 360 | Fin de simulación | ~120 | ~115 | [...] | [...] |

> Nota: `wait_time = 0.0` cuando hay un mostrador libre inmediatamente disponible. El tiempo de espera solo sube cuando todos los mostradores están ocupados.

---

## 7. Traducción humana

### Función `passenger` en pseudocódigo:

```
CUANDO llega un pasajero:
    Anota la hora de llegada
    Pide un mostrador
    SI hay mostradores libres → ocupa uno
    SI NO → espera en cola hasta que se libere uno
    
    Calcula cuánto esperó
    Elige un tiempo de atención al azar (entre 8 y 14 min)
    Espera ese tiempo (simula la atención)
    
    Guarda estadísticas
    Libera el mostrador
```

### Función `arrival_generator` en pseudocódigo:

```
REPITE para siempre:
    Espera un tiempo aleatorio (distribución exponencial)
    SI todavía estamos dentro del tiempo de simulación:
        Crea un pasajero nuevo y lanza su proceso
```

### Bloque principal en pseudocódigo:

```
Fijar aleatoriedad
Crear mundo virtual
Crear 4 mostradores
Crear diccionario de estadísticas vacío
Lanzar generador de llegadas
Ejecutar simulación 360 minutos
Calcular y mostrar estadísticas
```

---

## 8. Señala lo importante

### Partes críticas (no te las saltes):

- `yield req` en la función `passenger` — aquí ocurre la magia de la cola. Sin esto, no habría espera.
- `simpy.Resource(env, capacity=number_counters)` — define cuántos mostradores hay. Cambiar este número cambia toda la simulación.
- `env.run(until=sim_duration)` — arranca y controla toda la simulación.

### Partes que puedes ignorar al principio:

- El docstring (texto entre `"""`) de las funciones — es documentación, no afecta al comportamiento.
- El `if __name__ == "__main__":` — por ahora solo sabe que "es donde empieza el programa".
- Los detalles matemáticos de la distribución exponencial vs uniforme.

### Conceptos que deberías aprender aparte:

1. **Generadores en Python** (`yield`) — fundamental para entender SimPy.
2. **Distribuciones de probabilidad** (exponencial, uniforme) — para entender el modelo.
3. **Simulación de eventos discretos** — el paradigma que usa este código.
4. **Diccionarios en Python** — usados extensamente para las estadísticas.

---

## 9. Errores comunes

### Confundir `yield` con `return`

`return` termina la función. `yield` la pausa. Si cambias un `yield req` por `return req`, el pasajero no esperaría — desaparecería del sistema.

### Cambiar `capacity` sin ajustar la tasa de llegada

Si pones 1 mostrador con los mismos parámetros, la cola se disparará. Los parámetros del sistema están balanceados entre sí.

### Olvidar `np.random.seed()`

Sin fijar la semilla, cada ejecución da resultados diferentes. Útil para producción, pero dificulta depurar errores.

### Modificar `stats` fuera de la función `passenger`

El diccionario `stats` es compartido. Si añades código que lo modifica en otro lugar, puede corromper las estadísticas.

### Confundir tiempo real con tiempo simulado

`env.now` es tiempo **virtual** (minutos del aeropuerto simulado), no segundos reales de ejecución. La simulación de 360 minutos puede tardar milisegundos reales.

### El `while True` no es un bug

Los principiantes a menudo quieren "arreglarlo" añadiendo una condición de salida. No es necesario: SimPy detiene todos los procesos cuando `env.run()` termina.

---

## 10. Resumen final

### Si tuvieras que explicárselo a alguien mañana:

> "Este código simula un aeropuerto durante 6 horas. Los pasajeros llegan de forma aleatoria (en media, uno cada 3 minutos). Hay 4 mostradores de check-in, y cada uno tarda entre 8 y 14 minutos en atender a alguien. Si todos los mostradores están ocupados, el pasajero espera en cola.
>
> Al final, el programa te dice cuántos pasajeros llegaron, cuántos fueron atendidos, cuánto esperaron de media y cuánto fue su tiempo total en el aeropuerto.
>
> La librería SimPy gestiona el tiempo virtual y las colas automáticamente. El uso de `yield` es lo que permite que múltiples pasajeros 'vivan' al mismo tiempo dentro de la simulación, cada uno en su propio estado (esperando, siendo atendido, terminando)."

### Los 3 conceptos clave del programa:

| Concepto | Qué es en este código |
|----------|-----------------------|
| **Recurso compartido** | Los 4 mostradores (`simpy.Resource`) |
| **Proceso concurrente** | Cada pasajero es un proceso independiente |
| **Estadísticas acumuladas** | El diccionario `stats` recopila datos de todos los procesos |
