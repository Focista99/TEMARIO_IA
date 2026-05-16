# Explicación del código `ejercicio_simpy.py`

> Guía para principiantes, escrita como si fuera un ingeniero senior enseñando paso a paso.

---

## 1. Explicación general

### ¿Qué problema resuelve este código?

Imagina que tienes que estudiar cómo funciona un aparcamiento de coches eléctricos:
cuántos coches llegan, cuánto tiempo cargan, cuándo hay cola porque todos los enchufes están ocupados...

Hacer eso en la vida real costaría tiempo y dinero. En cambio, este código **simula** esos escenarios en milisegundos, sin necesidad de coches ni enchufes reales.

Esto se llama **simulación de eventos discretos**: el tiempo avanza solo cuando ocurre algo relevante (un coche llega, termina de cargar, etc.), en lugar de avanzar segundo a segundo.

### ¿Qué hace de principio a fin?

El programa muestra **cuatro ejemplos** que van de menos a más complejidad, todos relacionados con coches que aparcan o se cargan:

| Ejemplo | Qué simula |
|---------|-----------|
| 1 | Un coche que alterna entre aparcar y conducir |
| 2 | Un coche eléctrico que carga usando una clase (código más organizado) |
| 3 | Un coche que puede ser interrumpido mientras carga |
| 4 | Varios coches compartiendo una estación de carga con capacidad limitada |

### ¿Cuál es su objetivo principal?

Aprender a usar la librería **SimPy**, que es la herramienta de Python para hacer simulaciones de eventos discretos.

---

## 2. Flujo mental del programa

Piensa en el programa como un **director de teatro** que controla el tiempo:

```
DIRECTOR (SimPy):
  "¡Empieza la obra! El reloj está a t=0."
  "Coche A, es tu turno."
  → Coche A: "Voy a aparcar 5 minutos."
  DIRECTOR: avanza el reloj a t=5.
  → Coche A: "Ahora conduzco 2 minutos."
  DIRECTOR: avanza el reloj a t=7.
  → (se repite...)
```

El programa **no corre en tiempo real**. El reloj interno de SimPy salta directamente al siguiente evento. Si nada ocurre entre t=5 y t=100, el reloj salta de golpe.

**Esquema del flujo:**

```
Entrada: configuración (duración, capacidad de la estación, etc.)
   ↓
SimPy crea un entorno (el "mundo" simulado con su propio reloj)
   ↓
Se registran procesos (los "actores" de la simulación)
   ↓
env.run() → el director empieza a gestionar los eventos
   ↓
Cada proceso usa `yield` para "ceder el turno" y decir cuánto tiempo pasa
   ↓
Salida: mensajes en pantalla mostrando qué ocurre en cada instante t
```

---

## 3. Explicación por bloques

El código tiene cinco bloques:

```
┌─────────────────────────────┐
│  import simpy               │  ← Bloque 0: importar la librería
├─────────────────────────────┤
│  def car(env)               │  ← Bloque 1: Ejemplo 1 (función simple)
├─────────────────────────────┤
│  class ElectricCar          │  ← Bloque 2: Ejemplo 2 (clase básica)
├─────────────────────────────┤
│  class InterruptibleCar     │  ← Bloque 3: Ejemplo 3 (con interrupciones)
│  def driver(env, car_obj)   │
├─────────────────────────────┤
│  def car_with_bcs(...)      │  ← Bloque 4: Ejemplo 4 (recurso compartido)
├─────────────────────────────┤
│  if __name__ == "__main__"  │  ← Bloque 5: punto de entrada, ejecuta todo
└─────────────────────────────┘
```

---

### Bloque 0 — `import simpy`

```python
import simpy
```

**¿Qué hace?** Carga la librería SimPy para poder usarla.

**¿Qué es SimPy?**
SimPy (Simulation in Python) es una librería que te da herramientas para simular sistemas donde varias cosas ocurren al mismo tiempo pero en momentos distintos: colas en un banco, tráfico, redes, etc.

**Alternativas:** No hay una alternativa directa en Python para simulación de eventos discretos. SimPy es el estándar.

---

### Bloque 1 — Ejemplo 1: `def car(env)`

```python
def car(env):
    while True:
        print(f't = {env.now}: Parking (5u)')
        yield env.timeout(5)
        print(f't = {env.now}: Driving (2u)')
        yield env.timeout(2)
```

**Visión general:** Un coche que repite indefinidamente: aparca 5 unidades de tiempo, luego conduce 2 unidades de tiempo.

**Línea por línea:**

| Línea | Qué hace |
|-------|----------|
| `def car(env):` | Define una función llamada `car` que recibe el entorno simulado |
| `while True:` | Bucle infinito — el coche nunca para (SimPy lo detendrá cuando llegue al límite de tiempo) |
| `print(f't = {env.now}: ...')` | Imprime el tiempo actual de la simulación (`env.now`) |
| `yield env.timeout(5)` | **Pausa el proceso** durante 5 unidades de tiempo y cede el control al director |
| `yield env.timeout(2)` | Pausa 2 unidades más |

**¿Qué es `env.now`?**
Es el reloj interno de SimPy. Empieza en 0 y avanza cada vez que algún proceso hace `yield env.timeout(n)`.

**¿Qué es `f't = {env.now}'`?**
Es un **f-string** (cadena formateada). Las llaves `{}` insertan el valor de una variable dentro del texto. Por ejemplo:
```python
nombre = "Ana"
print(f"Hola, {nombre}")  # Imprime: Hola, Ana
```

**En el main:**
```python
env1 = simpy.Environment()   # Crea el "mundo" simulado
env1.process(car(env1))      # Registra el proceso "car" en ese mundo
env1.run(until=15)           # Ejecuta la simulación hasta t=15
```

**Salida esperada:**
```
t = 0: Parking (5u)
t = 5: Driving (2u)
t = 7: Parking (5u)
t = 12: Driving (2u)
t = 14: Parking (5u)
```

---

### Bloque 2 — Ejemplo 2: `class ElectricCar`

```python
class ElectricCar:
    def __init__(self, env):
        self.env = env
        self.action = env.process(self.run())

    def run(self):
        while True:
            yield self.env.process(self.charge(5))
            yield self.env.timeout(2)

    def charge(self, duration):
        yield self.env.timeout(duration)
        print(f't = {self.env.now}: Charge complete')
```

**Visión general:** Es lo mismo que el Ejemplo 1, pero organizado como una **clase**. Esto es útil cuando el objeto tiene estado interno (variables propias) o métodos que interactúan entre sí.

**¿Qué es una clase?**
Una clase es un molde para crear objetos. Si `car` del Ejemplo 1 es una función suelta, `ElectricCar` es un objeto que tiene su propio estado y comportamiento.

**Línea por línea:**

| Línea | Qué hace |
|-------|----------|
| `class ElectricCar:` | Define la clase (el molde) |
| `def __init__(self, env):` | Constructor: se ejecuta al crear un objeto `ElectricCar(env)` |
| `self.env = env` | Guarda el entorno como variable del objeto |
| `self.action = env.process(self.run())` | Registra el método `run` como proceso de SimPy inmediatamente al crear el objeto |
| `def run(self):` | El comportamiento principal: carga 5u, espera 2u, repite |
| `yield self.env.process(self.charge(5))` | Llama a `charge` como subproceso y espera a que termine |
| `def charge(self, duration):` | Subproceso: espera `duration` unidades y luego imprime |

**¿Qué es `self`?**
En Python, `self` es la forma en que un objeto se refiere a sí mismo. Como decir "mi entorno" en lugar de "el entorno".

**¿Por qué usar una clase aquí?**
Porque `charge` es un subproceso que puede crecer (por ejemplo, añadir lógica de batería, temperatura, etc.). Separarlo en métodos hace el código más limpio y extensible.

**Salida esperada:**
```
t = 5: Charge complete
t = 12: Charge complete
```
(Carga 5u → espera 2u → carga 5u → ...)

---

### Bloque 3 — Ejemplo 3: `class InterruptibleCar` + `def driver`

```python
class InterruptibleCar:
    def __init__(self, env):
        self.env = env
        self.action = env.process(self.run())

    def run(self):
        while True:
            try:
                yield self.env.process(self.charge(5))
                yield self.env.timeout(2)
            except simpy.Interrupt:
                print(f't = {self.env.now}: INTERRUPTED')
                yield self.env.timeout(2)

    def charge(self, duration):
        yield self.env.timeout(duration)


def driver(env, car_obj):
    yield env.timeout(3)
    car_obj.action.interrupt()
```

**Visión general:** Un coche que puede ser interrumpido a mitad de carga. El conductor (`driver`) espera 3 unidades y luego interrumpe al coche.

**Concepto clave: `try / except`**

```python
try:
    # Código que puede fallar o ser interrumpido
except simpy.Interrupt:
    # Qué hacer si nos interrumpen
```

Es como decir: "Intenta hacer esto. Si alguien te interrumpe, haz esto otro en su lugar."

**Línea por línea (las partes nuevas):**

| Línea | Qué hace |
|-------|----------|
| `try:` | Empieza un bloque "vigilado" |
| `yield self.env.process(self.charge(5))` | Intenta cargar 5 unidades |
| `except simpy.Interrupt:` | Si alguien llama a `.interrupt()` sobre este proceso, se captura aquí |
| `car_obj.action.interrupt()` | El driver lanza la interrupción al proceso del coche |

**¿Qué es `simpy.Interrupt`?**
Es un tipo especial de señal que SimPy puede enviar a un proceso para detenerlo antes de que termine. Es como si alguien te llamara al móvil mientras trabajas.

**En el main:**
```python
env3 = simpy.Environment()
icar = InterruptibleCar(env3)        # Crea el coche
env3.process(driver(env3, icar))     # Crea el driver (interrumpirá a t=3)
env3.run(until=15)
```

**Salida esperada:**
```
t = 3: INTERRUPTED
t = 10: INTERRUPTED   (si se repite)
...
```

---

### Bloque 4 — Ejemplo 4: Recurso compartido

```python
def car_with_bcs(env, name, bcs, t_arrival, t_charge):
    yield env.timeout(t_arrival)
    print(f't = {env.now}: {name} arrives and requests charger')
    with bcs.request() as req:
        yield req
        print(f't = {env.now}: {name} starts charging')
        yield env.timeout(t_charge)
        print(f't = {env.now}: {name} leaves')
```

**Visión general:** Varios coches intentan usar una estación de carga (`bcs = Battery Charging Station`) que solo tiene **2 enchufes**. Si llegan más de 2 coches a la vez, los demás esperan en cola.

**Línea por línea:**

| Línea | Qué hace |
|-------|----------|
| `yield env.timeout(t_arrival)` | El coche espera hasta su hora de llegada |
| `with bcs.request() as req:` | Pide un enchufe a la estación |
| `yield req` | **Espera** hasta que haya un enchufe libre (aquí puede formarse la cola) |
| `yield env.timeout(t_charge)` | Carga durante `t_charge` unidades |
| Al salir del `with` | SimPy libera automáticamente el enchufe |

**¿Qué es `with ... as`?**
Es un **gestor de contexto**. Garantiza que el recurso se libera automáticamente al salir del bloque, aunque ocurra un error. Equivale a:
```python
req = bcs.request()
yield req
# ... usar el recurso ...
bcs.release(req)   # SimPy lo hace solo con 'with'
```

**En el main:**
```python
bcs = simpy.Resource(env4, capacity=2)   # Estación con 2 enchufes
for name, t_arr, t_chg in [('A', 0, 5), ('B', 1, 5), ('C', 2, 5), ('D', 3, 5)]:
    env4.process(car_with_bcs(env4, name, bcs, t_arr, t_chg))
env4.run()
```

**¿Qué es `simpy.Resource`?**
Un recurso con capacidad limitada. Solo pueden usarlo `capacity` procesos a la vez. Los demás esperan automáticamente en una cola interna.

---

## 4. Sintaxis y librerías

### `yield` — La palabra más importante

`yield` es la clave de todo SimPy. Convierte una función normal en un **generador** (un proceso que puede pausarse y reanudarse).

```python
# Sin yield: función normal, se ejecuta de una vez
def normal():
    print("A")
    print("B")

# Con yield: generador, puede pausarse
def generator():
    print("A")
    yield  # pausa aquí
    print("B")
```

En SimPy, `yield env.timeout(n)` significa:
> "Pausa este proceso durante n unidades de tiempo y devuelve el control a SimPy."

### `env.timeout(n)`

Crea un evento que se activa después de `n` unidades de tiempo. Es el "temporizador" de SimPy.

### `env.process(generator)`

Registra un generador como proceso activo en el entorno. Sin esto, SimPy no sabe que el proceso existe.

### `env.run(until=n)`

Arranca la simulación y la detiene cuando el reloj llega a `n`. Sin argumento, corre hasta que no haya más eventos.

### `simpy.Resource(env, capacity=k)`

Crea un recurso con `k` unidades disponibles. Los procesos hacen `request()` para obtener una unidad y la liberan automáticamente con `with`.

### `f-strings` (`f'texto {variable}'`)

Forma moderna de insertar variables en cadenas de texto:
```python
t = 7
print(f"El tiempo es {t}")  # → El tiempo es 7
```

---

## 5. Lógica interna

### ¿Por qué usar `yield` en lugar de `time.sleep()`?

`time.sleep(5)` bloquea el programa entero durante 5 segundos reales.
`yield env.timeout(5)` simplemente avanza el reloj virtual 5 unidades y permite que otros procesos sigan ejecutándose. Es instantáneo para el ordenador.

### ¿Por qué el `while True` no es peligroso aquí?

Porque `env.run(until=15)` actúa como interruptor. SimPy detiene todos los procesos cuando el reloj llega a 15, aunque tengan bucles infinitos.

### ¿Por qué el Ejemplo 2 usa una clase y el 1 usa una función?

El Ejemplo 1 es suficientemente simple para una función. El Ejemplo 2 introduce `charge` como subproceso separado, lo cual es más natural como método de una clase. En proyectos reales, las clases son preferibles porque permiten guardar estado (batería actual, velocidad, etc.).

### ¿Qué patrón usa el Ejemplo 4?

El patrón **productor-consumidor con recurso compartido**. Es uno de los más usados en simulación:
- Productores: los coches que llegan
- Recurso: la estación con capacidad limitada
- Cola: SimPy la gestiona automáticamente

---

## 6. Estado interno y datos

### Ejemplo 1 — Evolución del reloj

| Evento | t antes | acción | t después |
|--------|---------|--------|-----------|
| Arranque | 0 | — | 0 |
| Parking | 0 | `yield timeout(5)` | 5 |
| Driving | 5 | `yield timeout(2)` | 7 |
| Parking | 7 | `yield timeout(5)` | 12 |
| Driving | 12 | `yield timeout(2)` | 14 |
| Parking | 14 | `yield timeout(5)` | 19 > 15 → STOP |

### Ejemplo 4 — Cola de la estación (2 enchufes)

| t | Evento | Enchufes libres | En cola |
|---|--------|----------------|---------|
| 0 | A llega y carga | 1 | — |
| 1 | B llega y carga | 0 | — |
| 2 | C llega, espera | 0 | C |
| 3 | D llega, espera | 0 | C, D |
| 5 | A termina, C empieza | 0 | D |
| 6 | B termina, D empieza | 0 | — |
| 10 | C termina | 1 | — |
| 11 | D termina | 2 | — |

---

## 7. Traducción humana

### `yield env.timeout(5)` en humano:
> "Para el reloj. Avanza 5 unidades. Cuando llegue ese momento, continúa desde aquí."

### `with bcs.request() as req: yield req` en humano:
> "Pide un enchufe libre. Si no hay ninguno, espera en la cola. Cuando te asignen uno, continúa. Al salir de este bloque, devuelve el enchufe automáticamente."

### `except simpy.Interrupt:` en humano:
> "Si alguien me interrumpe mientras espero, en lugar de fallar, ejecuta este bloque alternativo."

### El bucle `for name, t_arr, t_chg in [...]` en humano:
> "Para cada coche de la lista, crea un proceso independiente con su nombre, hora de llegada y tiempo de carga."

---

## 8. Señala lo importante

### Partes críticas (no las ignores)

- `yield env.timeout(n)` → El corazón de SimPy. Sin esto, no hay simulación.
- `env.process(...)` → Sin esto, el proceso no existe para SimPy.
- `env.run(until=n)` → Sin esto, nada se ejecuta.
- `with bcs.request() as req: yield req` → El patrón para usar recursos compartidos.

### Partes que puedes ignorar al principio

- La diferencia entre función y clase (Ejemplos 1 vs 2). Son equivalentes funcionalmente.
- `except simpy.Interrupt` → Solo relevante si necesitas interrupciones.
- El `if __name__ == "__main__":` → Es una convención de Python para indicar el punto de entrada. Por ahora, piensa en él como "aquí empieza el programa".

### Conceptos que deberías aprender aparte

| Concepto | Por qué importa aquí |
|----------|---------------------|
| Generadores de Python (`yield`) | Es la base de cómo SimPy funciona internamente |
| Clases y objetos en Python | Para entender los Ejemplos 2 y 3 |
| `try / except` | Para entender el Ejemplo 3 |
| Gestores de contexto (`with`) | Para entender el Ejemplo 4 |

---

## 9. Errores comunes

### Error 1: Olvidar `yield`
```python
# MAL: esto no pausa nada, SimPy no sabe que debe esperar
env.timeout(5)

# BIEN:
yield env.timeout(5)
```

### Error 2: Olvidar `env.process()`
```python
# MAL: la función existe pero SimPy no la ejecuta
env1 = simpy.Environment()
car(env1)           # ← esto no hace nada
env1.run(until=15)

# BIEN:
env1.process(car(env1))
```

### Error 3: Llamar `env.run()` sin registrar procesos
Si no hay procesos, `env.run()` termina inmediatamente sin imprimir nada.

### Error 4: No capturar `simpy.Interrupt`
Si un proceso recibe una interrupción y no tiene `except simpy.Interrupt`, el programa lanza una excepción y se rompe.

### Error 5: Modificar `capacity` del recurso después de crearlo
`simpy.Resource` no permite cambiar la capacidad en tiempo de ejecución. Si necesitas capacidad dinámica, hay que usar `simpy.PreemptiveResource` u otras estrategias.

---

## 10. Resumen final

**Si tuvieras que explicárselo a alguien mañana:**

> Este programa usa SimPy para simular coches que aparcan, se cargan o esperan turno en una estación. SimPy controla un reloj virtual: los procesos usan `yield` para decirle al reloj "avanza X unidades" y ceder el turno a otros procesos. Los cuatro ejemplos van de lo más simple (una función con bucle infinito) hasta lo más complejo (varios coches compartiendo una estación con capacidad limitada, donde SimPy gestiona la cola automáticamente). La clave es entender que `yield env.timeout(n)` no es un `sleep` real: es instantáneo para el ordenador y solo avanza el reloj virtual.

---

*Archivo generado automáticamente como guía de estudio para `ejercicio_simpy.py`.*
