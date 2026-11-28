---
id: PROG-EX-DIC-05
asignatura: Programación
tema: Diccionarios y conjuntos
subtema: Selección de versiones correctas
dificultad: media
peso_examen: 2
tipo: Ejercicio de selección de versiones
fuente: Hoja de ejercicios de traza con diccionarios (pe_tc_59_voyu.md), pregunta 2
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Traza con diccionarios, pregunta 2: ¿Qué versiones de contar_duplicados son correctas?

Referencia: hoja de ejercicios de traza con diccionarios (archivo pe_tc_59_voyu.md). Enunciado completo en esta nota, transcrito del original.

La función `contar_duplicados(xs)` debe devolver una lista con los elementos de `xs` que aparecen más de una vez, sin repetir el elemento en el resultado final (es decir, elementos únicos duplicados).

Marca con una [X] todas las versiones que cumplen correctamente con esta definición para cualquier lista de enteros.

**A**

```python
def contar_duplicados(xs):
    res = [] 
    for x in xs:
        if xs.count(x) > 1 and x not in res:
            res.append(x) 
    return res
```

**B**

```python
def contar_duplicados(xs): 
    result = [] 
    for x in xs:
        if x in result:
            break
        result.append(x)
    return result
```

**C**

```python
def contar_duplicados(xs):
    d = {}
    for x in xs:
        d[x] = d.get(x, 0) + 1
    result = []
    for k, v in d.items():
        if v > 1:
            result.append(k)
    return result
```

**D**

```python
def contar_duplicados(xs):
    uniques = set()
    for i in range(len(xs)):
        if xs[i] not in uniques:
            uniques.add(xs[i])
        else:
            xs.pop(i)
    return xs
```

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
