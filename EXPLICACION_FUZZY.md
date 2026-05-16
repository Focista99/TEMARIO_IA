# Explicación de `fuzzy.py` — Calculadora de Propina con Lógica Difusa

> **Para quién es esto:** alguien que sabe programar básico pero no conoce lógica difusa ni las librerías usadas.  
> **Nivel de profundidad:** ingeniero senior explicando a alguien técnico pero sin experiencia en el tema.

---

## ⚠️ Aviso previo: el código tiene bugs

Antes de empezar la explicación, es importante saber que **este código tiene varios errores** que impedirían que funcione tal como está. Los iré señalando a lo largo del documento y los resumo todos al final. Esto es muy común en código de aprendizaje o en borradores, y entender los errores también es parte del aprendizaje.

---

## 1. Explicación general

### ¿Qué problema resuelve?

Imagina que vas a un restaurante. Al final de la cena, tienes que decidir cuánta propina dejar. La pregunta es: **¿cómo decides cuánto dar si la calidad de la comida fue "más o menos buena" y el servicio fue "bastante bueno"?**

Los humanos razonamos con palabras vagas como *"bueno"*, *"regular"* o *"malo"*, no con números exactos. Este programa imita esa forma de pensar usando algo llamado **lógica difusa** (*fuzzy logic* en inglés).

### ¿Qué hace de principio a fin?

1. Recibe dos puntuaciones del 0 al 10: una para la **calidad de la comida** y otra para el **servicio**.
2. Las convierte en conceptos vagos como "malo", "regular" o "bueno".
3. Aplica reglas del tipo: *"si la comida fue buena O el servicio fue bueno → propina alta"*.
4. Calcula un porcentaje de propina entre 0% y 25%.
5. Opcionalmente muestra gráficas de cómo funciona el sistema internamente.

### ¿Cuál es su objetivo principal?

Demostrar cómo funciona un **sistema de lógica difusa** aplicado a un problema cotidiano (la propina de un restaurante).

---

## 2. Flujo mental del programa

Piensa en el programa como una caja con tres fases:

```
[ENTRADAS] ──► [MOTOR DIFUSO] ──► [SALIDA]
  comida: 6.5     reglas lógicas    propina: X%
  servicio: 9.8   triangulos
```

Paso a paso:

1. **Defines el universo de discurso**: "La calidad va de 0 a 10" y "La propina va de 0 a 25%".
2. **Defines conjuntos difusos**: qué significa "malo", "regular" y "bueno" dentro de esa escala.
3. **Defines reglas**: si esto y aquello, entonces esto otro.
4. **Das valores reales** (6.5, 9.8).
5. El motor convierte esos números en grados de pertenencia a cada categoría.
6. Aplica las reglas y combina los resultados.
7. **Devuelve un número concreto** (el porcentaje de propina).

### Analogía simple

Es como un semáforo humano:
- Verde (bueno) → sigo
- Amarillo (regular) → voy con cuidado
- Rojo (malo) → paro

Pero en lógica difusa, un color puede ser *un poco rojo y bastante amarillo al mismo tiempo*. No todo es blanco o negro.

---

## 3. Explicación por bloques

### Bloque 1 — Importaciones (líneas 1–4)

```python
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt
```

**Qué hace:** Carga las librerías (herramientas externas) que el programa necesita.

**Línea por línea:**

| Línea | Qué importa | Para qué sirve aquí |
|---|---|---|
| `import numpy as np` | NumPy | Crear rangos de números (0, 1, 2, …, 10) |
| `import skfuzzy as fuzz` | scikit-fuzzy | Las funciones matemáticas de lógica difusa |
| `from skfuzzy import control as ctrl` | Módulo de control de skfuzzy | Las variables difusas, reglas y simulación |
| `import matplotlib.pyplot as plt` | Matplotlib | Mostrar gráficas |

---

### Bloque 2 — La clase `TipCalculator` (línea 6)

```python
class TipCalculator:
```

**Qué hace:** Define un "molde" para crear una calculadora de propinas. En programación orientada a objetos, una **clase** es como un plano de construcción: define qué tiene y qué puede hacer un objeto.

**Término técnico — Clase:** Un molde o plantilla. Cuando escribes `TipCalculator()` más adelante, estás construyendo un objeto real a partir de ese molde.

---

### Bloque 3 — El constructor `__init__` (líneas 7–29)

```python
def __init__(self):
```

**Qué hace:** Es el método que se ejecuta automáticamente cuando creas un objeto `TipCalculator()`. Aquí se define toda la estructura del sistema difuso.

**Término técnico — `__init__`:** "Constructor". Es el método especial que Python llama solo cuando haces `objeto = MiClase()`. Prepara el objeto con sus valores iniciales.

**Término técnico — `self`:** Referencia al objeto mismo. Cuando escribes `self.quality`, estás diciendo "la variable `quality` que pertenece a *este* objeto específico".

#### Sub-bloque 3a — Definición de variables difusas (líneas 11–13)

```python
self.quality = ctrl.Antecedent(np.arange(0,11,1), "quality")
self.service = ctrl.Antecedent(np.arange(0,11,1), "service")
self.tip = ctrl.Consequent(np.arange(0,26,1), "tip")
```

**Qué hace:** Define las variables que el sistema va a manejar.

**Término técnico — Antecedent (antecedente):** Variable de entrada en un sistema difuso. Lo que *metes* al sistema.

**Término técnico — Consequent (consecuente):** Variable de salida. Lo que el sistema *devuelve*.

**`np.arange(0, 11, 1)`:** Crea la lista `[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]`. Los parámetros son: inicio, fin (exclusivo), paso.

```
np.arange(0, 11, 1)  →  [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
                          ↑            ↑                  ↑
                        inicio      fin (no incluido)   paso
```

Esto define el **universo de discurso**: los valores posibles que puede tomar cada variable. `quality` y `service` van de 0 a 10; `tip` va de 0 a 25.

> **Bug aquí:** En las líneas 11 y 12, el código original dice `np.arrange` (con una "r" de más). La función correcta es `np.arange`. Es un error tipográfico que hace que el programa falle.

#### Sub-bloque 3b — Funciones de membresía automáticas (líneas 16–17)

```python
self.quality.automf(3)
self.service.automf(3)
```

**Qué hace:** Crea automáticamente 3 categorías difusas para `quality` y `service`:
- `"poor"` (malo)
- `"average"` (regular)
- `"good"` (bueno)

**Término técnico — Función de membresía:** Una función que dice *cuánto* pertenece un valor a una categoría. Por ejemplo, un 5 sobre 10 pertenece un 100% a "average", pero un 7 pertenece quizás un 60% a "good" y un 40% a "average".

**Término técnico — `automf(3)`:** Genera tres triángulos superpuestos distribuidos uniformemente en el rango. El `3` indica que quieres 3 categorías.

Visualmente:

```
Pertenencia
1.0 |  /\        /\        /\
    | /  \      /  \      /  \
    |/    \    /    \    /    \
0.0 +------\--/------\--/------\--
    0       5         8        10
         poor    average     good
```

#### Sub-bloque 3c — Funciones de membresía manuales para la propina (líneas 20–22)

```python
self.tip["low"] = fuzz.trimf(self.tip.universe, [0, 0, 13])
self.tip["medium"] = fuzz.trimf(self.tip.universe, [0, 13, 25])
self.tip["high"] = fuzz.trimf(self.tip.universe, [13, 25, 25])
```

**Qué hace:** Define manualmente las categorías para la propina: baja, media y alta.

**`fuzz.trimf`:** Crea un triángulo difuso. Los tres números son `[inicio, pico, fin]`.

```
"low":    [0, 0, 13]   →  máximo en 0,  termina en 13
"medium": [0, 13, 25]  →  máximo en 13, va de 0 a 25
"high":   [13, 25, 25] →  empieza en 13, máximo en 25
```

Visualmente:

```
       low      medium      high
1.0 |\ /\        /\        /\ /|
    | X  \      /  \      /  X |
    |/ \  \    /    \    /  / \|
0.0 +---\--\--/------\--/--/---+
    0    5  10   13  18  22   25
```

#### Sub-bloque 3d — Las reglas del sistema (líneas 25–29)

```python
rule1 = ctrl.Rule(self.quality["poor"] or self.service["poor"], self.tip["low"])
rule2 = ctrl.Rule(self.service["average"], self.tip["medium"])
rule3 = ctrl.Rule(self.quality["good"] or self.service["good"], self.tip["high"])

self.ctrl = ctrl.ControlSystem([rule1, rule2, rule3])
```

**Qué hace:** Define las reglas de decisión. Son del tipo SI … ENTONCES …

| Regla | Condición | Resultado |
|---|---|---|
| rule1 | Si la comida es mala O el servicio es malo | Propina baja |
| rule2 | Si el servicio es regular | Propina media |
| rule3 | Si la comida es buena O el servicio es bueno | Propina alta |

**`ctrl.ControlSystem([...])`:** Agrupa todas las reglas en un sistema de control listo para usarse.

> **Bug aquí:** El operador `or` de Python no funciona con objetos difusos. Hay que usar el operador `|` (pipe/barra vertical). También hay un error tipográfico: `"avarage"` debería ser `"average"`.

---

### Bloque 4 — Método `calculate_tip` (líneas 31–48)

> **Bug de indentación:** Este método y el siguiente (`visualize`) están escritos fuera de la clase. En Python, la indentación define si algo pertenece a una clase. Al no tener sangría, Python los trata como funciones sueltas, no como métodos de `TipCalculator`.

```python
def calculate_tip(self, service_quality, food_quality):
    sim = ctrl.ControlSystem(self.ctrl)
    sim.input["quality"] = food_quality
    sim.input["service"] = service_quality
    sim.compute()
    return sim.output("tip")
```

**Qué hace:** Toma los valores reales (como 9.8 y 6.5), los mete en el sistema difuso, lo ejecuta y devuelve el porcentaje de propina.

**Línea por línea:**

- `sim = ctrl.ControlSystem(self.ctrl)` — Crea una simulación a partir del sistema de reglas. *(Bug: debería ser `ctrl.ControlSystemSimulation(self.ctrl)`)*
- `sim.input["quality"] = food_quality` — Le dice al sistema: "la calidad de la comida es este número".
- `sim.compute()` — Ejecuta el motor difuso: aplica las reglas y calcula la salida.
- `return sim.output("tip")` — Devuelve el resultado. *(Bug: debería ser `sim.output["tip"]` con corchetes, no paréntesis)*

---

### Bloque 5 — Método `visualize` (líneas 50–56)

```python
def visualize(self):
    self.quality.view()
    self.service.view()
    self.tip.view()
    plt.show()
```

**Qué hace:** Abre tres ventanas con gráficas que muestran las funciones de membresía de cada variable.

- `.view()` — Genera la gráfica de una variable difusa.
- `plt.show()` — Muestra todas las gráficas en pantalla.

---

### Bloque 6 — Punto de entrada del programa (líneas 58–62)

```python
if __name__ == "__main__":
    calculator = TipCalculator()
    tip = calculator.calculate_tip(service_quality=9.8, food_quality=6.5)
    print(f'Propina + {round(tip, 2)}%')
    calculator.visualize()
```

**Qué hace:** Es el "botón de inicio". Aquí el programa crea la calculadora, la usa y muestra el resultado.

**Término técnico — `if __name__ == "__main__":`:** En Python, cuando ejecutas un archivo directamente (no lo importas desde otro), `__name__` vale `"__main__"`. Este bloque garantiza que el código solo se ejecute cuando lanzas el archivo directamente, no cuando otro programa lo importa.

**`f'Propina + {round(tip, 2)}%'`:** Es un *f-string* (cadena formateada). Las llaves `{}` permiten meter variables dentro del texto. `round(tip, 2)` redondea el número a 2 decimales.

---

## 4. Sintaxis y librerías

### NumPy (`numpy`)

**¿Qué es?** Una librería para trabajar con arrays de números de forma rápida y eficiente.

**¿Por qué se usa aquí?** Solo para crear rangos de números con `np.arange`. Es la forma estándar de definir los universos de discurso en skfuzzy.

**Alternativa:** `range()` de Python puro, pero skfuzzy espera arrays de NumPy, no listas normales.

### scikit-fuzzy (`skfuzzy`)

**¿Qué es?** Una librería especializada en lógica difusa para Python.

**¿Por qué se usa aquí?** Es la herramienta principal del programa. Proporciona:
- Variables difusas (`Antecedent`, `Consequent`)
- Funciones de membresía (`trimf`)
- El motor de inferencia (`ControlSystem`, `ControlSystemSimulation`)

**Alternativa:** Implementarlo a mano con matemáticas, pero sería mucho más complejo.

### Matplotlib (`matplotlib.pyplot`)

**¿Qué es?** La librería de gráficas más usada en Python.

**¿Por qué se usa aquí?** Para mostrar visualmente cómo se ven las funciones de membresía.

**Alternativa:** No usar gráficas. La lógica del programa funciona sin ella.

### Clases y `self`

Una **clase** en Python es una forma de agrupar datos y funciones relacionadas. `self` es siempre el primer parámetro de los métodos de una clase y se refiere al objeto actual.

```python
class Ejemplo:
    def __init__(self):
        self.nombre = "hola"   # dato que pertenece al objeto

    def saludar(self):
        print(self.nombre)     # usa el dato del objeto

e = Ejemplo()
e.saludar()  # imprime: hola
```

---

## 5. Lógica interna

### ¿Qué es la lógica difusa?

En lógica clásica, algo es verdadero (1) o falso (0). En lógica difusa, algo puede ser *parcialmente verdadero*: un número entre 0 y 1.

**Ejemplo:** ¿Es "alta" una persona de 1.75m?
- Lógica clásica: sí o no (depende del umbral que definas).
- Lógica difusa: *bastante alta* (0.7), pero no completamente (1.0).

### Las tres fases del motor difuso

1. **Fuzzificación:** Convertir los números de entrada en grados de pertenencia.
   - Entrada: `service = 9.8`
   - Salida: `poor=0.0, average=0.02, good=0.98`

2. **Inferencia:** Aplicar las reglas con esos grados de pertenencia.
   - Si `good=0.98` → `tip["high"]` se activa con fuerza 0.98

3. **Defuzzificación:** Convertir los resultados difusos en un número concreto.
   - Combinar los triángulos activados y encontrar el "centro de gravedad"
   - Salida: `tip = 19.5%`

### ¿Por qué este diseño?

El autor eligió este diseño porque:
- Es el ejemplo clásico introductorio de lógica difusa (la propina del restaurante es un tutorial estándar en todos los libros del tema).
- Una clase agrupa todo el sistema para que sea reutilizable.
- Las reglas son fácilmente modificables sin tocar el resto del código.

---

## 6. Estado interno y datos

### Ejemplo de ejecución con `food_quality=6.5, service_quality=9.8`

#### Paso 1 — Fuzzificación de `quality = 6.5`

La función `automf(3)` crea triángulos de 0 a 10:

| Categoría | Grado de pertenencia para 6.5 |
|---|---|
| `poor` | ~0.0 |
| `average` | ~0.35 |
| `good` | ~0.65 |

*(Un 6.5 es más "bueno" que "regular", pero no completamente bueno)*

#### Paso 2 — Fuzzificación de `service = 9.8`

| Categoría | Grado de pertenencia para 9.8 |
|---|---|
| `poor` | ~0.0 |
| `average` | ~0.0 |
| `good` | ~0.98 |

*(Un 9.8 es casi completamente "bueno")*

#### Paso 3 — Aplicación de reglas

| Regla | Activación |
|---|---|
| rule1 (poor→low) | max(0.0, 0.0) = 0.0 — casi sin efecto |
| rule2 (average→medium) | 0.0 — sin efecto |
| rule3 (good→high) | max(0.65, 0.98) = 0.98 — muy activa |

#### Paso 4 — Defuzzificación

Con rule3 muy activada apuntando a `"high"` (triángulo de 13 a 25), el centro de masa estará cerca de ~20-22%.

---

## 7. Traducción humana

### `__init__` en pseudocódigo

```
CUANDO se crea una TipCalculator:
    Definir que "calidad" puede valer entre 0 y 10
    Definir que "servicio" puede valer entre 0 y 10
    Definir que "propina" puede valer entre 0 y 25

    Crear 3 categorías para calidad: mala, regular, buena
    Crear 3 categorías para servicio: mala, regular, buena

    Crear 3 categorías para propina:
        baja    → triángulo que pesa más cerca de 0
        media   → triángulo que pesa más cerca de 13
        alta    → triángulo que pesa más cerca de 25

    REGLA 1: Si calidad es mala O servicio es malo  → propina baja
    REGLA 2: Si servicio es regular                 → propina media
    REGLA 3: Si calidad es buena O servicio es bueno → propina alta

    Guardar el sistema de reglas
```

### `calculate_tip` en pseudocódigo

```
FUNCIÓN calcular_propina(calidad_servicio, calidad_comida):
    Crear una simulación con las reglas guardadas
    Decirle al sistema: la comida vale X
    Decirle al sistema: el servicio vale Y
    Ejecutar el motor difuso
    Devolver el resultado numérico de la propina
```

### `fuzz.trimf(universo, [a, b, c])` simplificado

```
Crea un triángulo sobre los números del universo:
    - Vale 0 antes de 'a'
    - Sube de 0 a 1 entre 'a' y 'b'
    - Baja de 1 a 0 entre 'b' y 'c'
    - Vale 0 después de 'c'
```

---

## 8. Señala lo importante

### Partes críticas (no ignorar)

- **Las reglas (rule1, rule2, rule3):** Son el corazón del sistema. Cambia las reglas y cambia completamente el comportamiento.
- **Las funciones de membresía de `tip`:** Definen qué significa "propina baja/media/alta" numéricamente.
- **`ctrl.ControlSystem` y `ControlSystemSimulation`:** Son la diferencia entre *definir* el sistema y *ejecutarlo*.

### Partes que puedes ignorar al principio

- `visualize()`: Es solo para ver gráficas, no afecta el cálculo.
- Los detalles de cómo funciona `automf(3)` por dentro.
- El algoritmo exacto de defuzzificación (centroide).

### Conceptos que deberías estudiar aparte

1. **Programación orientada a objetos en Python** — clases, `self`, `__init__`
2. **NumPy básico** — arrays, `arange`
3. **Lógica difusa** — conjuntos difusos, funciones de membresía, reglas SI-ENTONCES
4. **f-strings en Python** — formatear cadenas de texto

---

## 9. Errores comunes

### Errores que ya están en el código

| Línea | Error | Corrección |
|---|---|---|
| 11, 12 | `np.arrange` | `np.arange` (sin la "r" extra) |
| 25, 27 | `or` con objetos difusos | Usar `\|` en su lugar |
| 26 | `"avarage"` (typo) | `"average"` |
| 31, 50 | Métodos fuera de la clase (indentación incorrecta) | Añadir 4 espacios de sangría |
| 42 | `ctrl.ControlSystem(self.ctrl)` | `ctrl.ControlSystemSimulation(self.ctrl)` |
| 48 | `sim.output("tip")` con paréntesis | `sim.output["tip"]` con corchetes |

### Errores que podrías cometer si modificas el código

1. **Cambiar los nombres de categorías sin actualizar las reglas.** Si renombras `"poor"` a `"malo"` en `automf`, tienes que actualizarlo en todas las reglas también.

2. **Usar valores fuera del rango.** Si defines el universo de 0 a 10 y metes un 11, el sistema puede comportarse de forma inesperada.

3. **Olvidar el `self`** al acceder a atributos de la clase dentro de un método.

4. **Confundir `ControlSystem` con `ControlSystemSimulation`.** El primero define las reglas; el segundo las ejecuta con valores reales.

5. **Modificar las reglas sin entender la lógica difusa.** Una regla mal escrita puede producir resultados que parecen correctos pero son matemáticamente incorrectos.

---

## 10. Resumen final

### Si tuvieras que explicárselo a alguien mañana

> Este programa es una **calculadora de propinas inteligente** que usa **lógica difusa**: en vez de decir "si el servicio es mayor de 7 entonces da el 20%", razona como un humano: *"el servicio fue bastante bueno, así que la propina debería ser bastante alta"*.
>
> Internamente crea tres variables: calidad de comida, calidad de servicio (ambas de 0 a 10) y propina (de 0% a 25%). Divide cada variable en tres categorías difusas con forma de triángulo: malo, regular y bueno. Luego aplica tres reglas sencillas del tipo SI…ENTONCES para decidir la propina. El motor difuso combina esas reglas matemáticamente y devuelve un número concreto.
>
> **El flujo es:** número real → grado de pertenencia → aplicar reglas → combinar resultados → número real de salida.
>
> **Lo más importante:** las reglas son el corazón. Todo lo demás es infraestructura matemática para que esas reglas funcionen con valores imprecisos.
>
> **El código tiene bugs** (typos, indentación, operadores incorrectos), pero la estructura y la idea están bien planteadas.

---

*Documento generado para explicar `fuzzy.py` — calculadora de propina con lógica difusa usando scikit-fuzzy.*
