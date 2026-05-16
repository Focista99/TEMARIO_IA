# Explicación de `gym.py` — Guía para principiantes técnicos

---

## 1. Explicación general

### ¿Qué problema resuelve este código?

Este código pone a prueba un entorno de inteligencia artificial llamado **CartPole** (un palo que hay que equilibrar sobre un carrito) durante 200 pasos, tomando **acciones completamente aleatorias**, y al final muestra cuánta puntuación acumuló.

Piénsalo como un videojuego en el que un personaje se mueve al azar sin ninguna estrategia. El código no aprende ni toma decisiones inteligentes; simplemente juega y mide el resultado.

### ¿Qué hace de principio a fin?

1. Crea el entorno del juego (CartPole).
2. Lo resetea (lo pone en estado inicial).
3. Durante 200 turnos, elige una acción aleatoria y la ejecuta.
4. Suma los puntos obtenidos en cada turno.
5. Si el juego termina antes de los 200 turnos, lo reinicia.
6. Al final, imprime la puntuación total.

### ¿Cuál es su objetivo principal?

Verificar que el entorno funciona correctamente y servir como punto de partida antes de añadir un agente inteligente (un algoritmo de aprendizaje por refuerzo).

---

## 2. Flujo mental del programa

Imagina que eres un árbitro en un partido de tenis de mesa y un jugador juega con los ojos vendados:

```
PREPARAR la mesa         → gym.make(...)
PONER la pelota          → env.reset()
REPETIR 200 veces:
    JUGADOR golpea al azar   → env.action_space.sample()
    VER qué pasó             → env.step(action)
    SUMAR puntos             → total_reward += reward
    SI pelota cae al suelo   → reiniciar el juego → env.reset()
RECOGER la mesa          → env.close()
ANUNCIAR puntuación      → print(...)
```

**Qué entra:** nada desde el exterior (no se leen archivos ni datos del usuario).

**Qué transforma:** el estado del entorno en cada paso.

**Qué devuelve:** imprime la puntuación total acumulada en consola.

---

## 3. Explicación por bloques

### Bloque 1 — Importar la librería

```python
import gymnasium as gym
```

Le dice a Python: *"quiero usar la librería `gymnasium` y la llamaré `gym` para escribir menos"*.

> **Término técnico — importar:** traer código escrito por otros para usarlo en tu programa. Como incluir un manual de instrucciones antes de montar algo.

---

### Bloque 2 — Punto de entrada del programa

```python
if __name__ == "__main__":
```

**Qué hace:** garantiza que el código dentro solo se ejecute cuando lanzas este archivo directamente, no cuando otro archivo lo importa.

**Analogía:** es como poner una etiqueta que dice *"solo abrir si este es el paquete principal"*.

---

### Bloque 3 — Crear y preparar el entorno

```python
env = gym.make("CartPole-v1", render_mode="human")
obs, info = env.reset()
total_reward = 0
```

**Línea a línea:**

| Línea | Qué hace |
|---|---|
| `gym.make("CartPole-v1", render_mode="human")` | Crea el entorno CartPole. `render_mode="human"` abre una ventana visual para verlo. |
| `env.reset()` | Reinicia el entorno a su estado inicial. Devuelve dos cosas: la observación y un diccionario con información extra. |
| `obs, info = ...` | Guarda esas dos cosas en variables separadas. |
| `total_reward = 0` | Inicializa el contador de puntos a cero. |

> **Término técnico — variable:** un cajón con nombre donde guardas un valor. `total_reward = 0` crea un cajón llamado `total_reward` con el valor `0`.

---

### Bloque 4 — Bucle principal (el corazón del programa)

```python
for _ in range(200):
    action = env.action_space.sample()
    obs, reward, terminated, truncated, info = env.step(action)
    total_reward += reward
    if terminated or truncated:
        obs, info = env.reset()
```

**Qué hace en conjunto:** repite 200 veces el ciclo de elegir una acción, ejecutarla y procesar el resultado.

**Línea a línea:**

| Línea | Qué hace |
|---|---|
| `for _ in range(200)` | Repite el bloque 200 veces. El `_` indica que no necesitamos saber en qué número de vuelta estamos. |
| `env.action_space.sample()` | Elige una acción aleatoria de las disponibles (en CartPole: mover el carrito a la izquierda o a la derecha). |
| `env.step(action)` | Ejecuta esa acción en el entorno. Devuelve 5 valores (ver tabla más abajo). |
| `total_reward += reward` | Suma el premio obtenido al total acumulado. `+=` es lo mismo que `total_reward = total_reward + reward`. |
| `if terminated or truncated` | Si el juego terminó (el palo cayó o se acabó el tiempo), reinicia. |

**Los 5 valores que devuelve `env.step()`:**

| Variable | Significado |
|---|---|
| `obs` | Nueva observación del entorno (posición del carrito, ángulo del palo, etc.) |
| `reward` | Puntos ganados en este paso (en CartPole, siempre es 1.0 si el palo sigue en pie) |
| `terminated` | `True` si el episodio terminó por condición interna (el palo cayó demasiado) |
| `truncated` | `True` si el episodio terminó por límite de tiempo |
| `info` | Diccionario con información extra (generalmente vacío en CartPole) |

---

### Bloque 5 — Cierre e impresión

```python
env.close()
print(f"Total reward: {total_reward}")
```

| Línea | Qué hace |
|---|---|
| `env.close()` | Cierra el entorno y libera recursos (como cerrar un programa correctamente). |
| `print(f"Total reward: {total_reward}")` | Imprime la puntuación. La `f` delante de las comillas activa las **f-strings** (ver sección 4). |

---

## 4. Sintaxis y librerías

### `import gymnasium as gym`

- **Para qué sirve:** `gymnasium` es una librería que proporciona entornos estándar para entrenar agentes de inteligencia artificial (aprendizaje por refuerzo).
- **Por qué se usa aquí:** ofrece CartPole ya implementado; no hay que programar la física del palo.
- **Alternativa:** `gym` (la versión antigua de OpenAI), aunque hoy `gymnasium` es la versión mantenida.

### `for _ in range(200)`

- `range(200)` genera los números del 0 al 199.
- `_` es una variable *desechable*: Python exige una variable en el `for`, pero aquí no la necesitamos, así que usamos `_` por convención para decir *"no me importa este valor"*.

### `obs, reward, terminated, truncated, info = env.step(action)`

- Esto se llama **desempaquetado de tupla**. La función devuelve 5 valores a la vez y Python los asigna a cada variable en orden.
- Es como recibir un paquete con 5 compartimentos y abrir cada uno en una caja distinta.

### f-string: `f"Total reward: {total_reward}"`

- La `f` antes de las comillas activa la **interpolación**: `{total_reward}` se reemplaza por el valor real de la variable.
- Sin `f`, imprimiría el texto literal `"Total reward: {total_reward}"` en lugar del número.
- **Ejemplo concreto:**
  ```python
  nombre = "Iago"
  print(f"Hola, {nombre}")   # → Hola, Iago
  print("Hola, {nombre}")    # → Hola, {nombre}
  ```

### `total_reward += reward`

- Atajo para `total_reward = total_reward + reward`.
- Toma el valor actual, le suma `reward`, y guarda el resultado en la misma variable.

---

## 5. Lógica interna

### ¿Por qué acciones aleatorias?

El programa **no pretende ganar**. Es un esqueleto (plantilla mínima) para probar que el entorno funciona. El siguiente paso sería reemplazar `env.action_space.sample()` por un algoritmo que aprenda qué acción tomar según la observación.

### ¿Por qué verificar `terminated or truncated`?

En Gymnasium, un episodio puede terminar de dos formas:
- **`terminated`:** condición interna del juego (el palo cayó demasiado).
- **`truncated`:** se alcanzó el límite máximo de pasos.

Si no reiniciáramos al detectar esto, el entorno quedaría en un estado inválido y las siguientes llamadas a `env.step()` darían error.

### ¿Por qué el `if __name__ == "__main__"`?

Si otro archivo importara este módulo, no queremos que el programa se ejecute automáticamente. Este patrón lo previene. En un script sencillo no es estrictamente necesario, pero es buena práctica.

---

## 6. Estado interno y datos

Traza de ejemplo de las primeras 3 iteraciones:

| Paso | Acción | Reward | terminated | truncated | total_reward |
|---|---|---|---|---|---|
| Inicio | — | — | — | — | 0 |
| 1 | 1 (derecha) | 1.0 | False | False | 1.0 |
| 2 | 0 (izquierda) | 1.0 | False | False | 2.0 |
| 3 | 1 (derecha) | 1.0 | True | False | 3.0 → reset |
| 4 (tras reset) | 0 (izquierda) | 1.0 | False | False | 4.0 |

En CartPole la acción es binaria: `0` = empujar carrito a la izquierda, `1` = empujar a la derecha.

La **observación** (`obs`) es un array con 4 números en cada paso:

```
[posición_carrito, velocidad_carrito, ángulo_palo, velocidad_angular_palo]
Ejemplo: [ 0.04,  0.03, -0.01,  0.02 ]
```

Aunque `obs` se actualiza en cada paso, este programa nunca la usa para decidir la acción (porque las acciones son aleatorias).

---

## 7. Traducción humana

El código completo en lenguaje humano:

```
Preparar el juego CartPole con ventana visual.
Poner el juego en estado inicial y empezar con 0 puntos.

Repetir 200 veces:
    Elegir una acción al azar (izquierda o derecha).
    Ejecutar esa acción en el juego.
    Anotar los puntos ganados.
    Si el juego terminó (palo caído o tiempo agotado):
        Reiniciar el juego desde el principio.

Cerrar el juego.
Mostrar los puntos totales acumulados.
```

La parte más confusa en versión simplificada:

```python
# Esta línea compleja...
obs, reward, terminated, truncated, info = env.step(action)

# ...significa esto:
resultado = env.step(action)
obs        = resultado[0]   # nueva foto del estado
reward     = resultado[1]   # puntos ganados ahora
terminated = resultado[2]   # ¿terminó el juego?
truncated  = resultado[3]   # ¿se agotó el tiempo?
info       = resultado[4]   # datos extra (ignorados aquí)
```

---

## 8. Señala lo importante

### Partes críticas (no tocar sin entender)

- `env.step(action)` y sus 5 valores de retorno — si desempaquetas mal, el programa falla.
- El `if terminated or truncated: env.reset()` — sin esto el entorno se rompe.
- `total_reward += reward` — aquí está la métrica principal.

### Partes que puedes ignorar al principio

- `render_mode="human"` — solo abre la ventana visual; puedes cambiarlo a `render_mode=None` para que vaya más rápido sin mostrar nada.
- `info` — este diccionario está vacío en CartPole; existe para entornos más complejos.
- `if __name__ == "__main__"` — no afecta al comportamiento si ejecutas el archivo directamente.

### Conceptos que conviene aprender aparte

| Concepto | Por qué es relevante aquí |
|---|---|
| Aprendizaje por refuerzo (RL) | Esta es la base de lo que haría un agente real |
| Arrays de NumPy | `obs` es un array NumPy; necesitarás entenderlo para usarlo |
| Bucles `for` en Python | El corazón del programa |
| Funciones que devuelven múltiples valores | `env.step()` y `env.reset()` los usan constantemente |

---

## 9. Errores comunes

### Error 1 — Olvidar desempaquetar todos los valores de `env.step()`

```python
# MAL: versión antigua de gym devolvía 4 valores, gymnasium devuelve 5
obs, reward, done, info = env.step(action)  # → ValueError: too many values to unpack
```

### Error 2 — No reiniciar tras `terminated` o `truncated`

Si continúas llamando a `env.step()` después de que el episodio terminó, el entorno devuelve resultados inválidos o lanza una excepción.

### Error 3 — Confundir `terminated` con `truncated`

Son distintos. `terminated` significa que el agente falló (el palo cayó). `truncated` significa que se acabó el tiempo límite (el agente sobrevivió el máximo). Para este código el tratamiento es el mismo, pero en algoritmos avanzados se tratan diferente.

### Error 4 — Olvidar la `f` en el f-string

```python
print(f"Total reward: {total_reward}")  # ✓ imprime el número
print("Total reward: {total_reward}")   # ✗ imprime el texto literal
```

### Error 5 — Cerrar el entorno antes de que termine el bucle

Si pones `env.close()` dentro del bucle, el programa falla en la segunda iteración porque el entorno ya no existe.

---

## 10. Resumen final

**Si mañana tuvieras que explicárselo a alguien en 60 segundos:**

> "Este programa arranca un juego llamado CartPole, donde hay un palo sobre un carrito y hay que mantenerlo equilibrado. Durante 200 turnos, el programa elige movimientos completamente al azar (ni siquiera intenta ganar). Cada turno que el palo sigue en pie suma 1 punto. Si el palo cae, reinicia el juego. Al final imprime cuántos puntos acumuló en total. Es básicamente el 'Hello World' del aprendizaje por refuerzo: comprueba que el entorno funciona antes de añadir un algoritmo inteligente."

**La puntuación máxima posible** sería 200 (si el palo sobrevive los 200 turnos sin caer). Con acciones aleatorias, lo normal es conseguir entre 10 y 30 puntos por episodio.

---

*Generado como guía didáctica para `gym.py` — CartPole con acciones aleatorias usando Gymnasium.*
