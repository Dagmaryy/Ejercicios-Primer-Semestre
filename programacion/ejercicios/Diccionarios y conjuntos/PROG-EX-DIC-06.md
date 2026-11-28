---
id: PROG-EX-DIC-06
asignatura: Programación
tema: Diccionarios y conjuntos
subtema: Qué imprime: aliasing y copias
dificultad: media
peso_examen: 2
tipo: Ejercicio de traza
fuente: Hoja de ejercicios de traza con diccionarios (pe_tc_59_voyu.md), pregunta 3
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Traza con diccionarios, pregunta 3: ¿Qué imprime cada programa? (a)–(c)

Referencia: hoja de ejercicios de traza con diccionarios (archivo pe_tc_59_voyu.md). Enunciado completo en esta nota, transcrito del original.

Escribe exactamente lo que imprime cada uno de los siguientes programas en Python.

**(a)**

```python
a = [1, 2]
b = [a, a]
a.append(3)
print(b)
```

Imprime: ___________________________

**(b)**

```python
def actualizar(d, k):
    d = dict(d)
    d[k] = d.get(k, 0) + 1
    return d

x = {"a": 1}
y = actualizar(x, "a")
z = actualizar(y, "a")
print(x, y, z)
```

Imprime: ___________________________

**(c)**

```python
r = []
for i in range(1, 4):
    for j in range(i, 4):
        if i * j % 2 == 0:
            continue
        r.append(i * 10 + j)
print(r)
```

Imprime: ___________________________

## También aparece como

- Aparición relacionada: el inciso (b) es casi idéntico al inciso (a) de la pregunta 6 del examen parcial de Programación, Versión A (curso 2026-2027): allí la función se llama `add_one` y se combina con un alias `c = a`; está en PROG-EX-DIC-03.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
