---
id: PROG-EX-DIC-03
asignatura: Programación
tema: Diccionarios y conjuntos
subtema: Qué imprime: copias, aliasing y ámbito
dificultad: alta
peso_examen: 3
tipo: Problema de examen
fuente: Examen parcial de Programación, Versión A (curso 2026-2027), pregunta 6
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Examen parcial, Versión A, pregunta 6: ¿Qué imprime cada programa? (a)–(e)

Referencia: examen parcial de Programación, Versión A, curso 2026-2027 (archivo examen-A_58_u0yo.pdf). Enunciado completo en esta nota, transcrito del PDF original.

¿Qué imprime cada programa?

**(a)**

```python
def add_one(d, k):
    d = dict(d)
    d[k] = d.get(k, 0) + 1
    return d

a = {"x": 1}
b = add_one(a, "x")
c = a
c["y"] = add_one(b, "x")["x"]
print(a, len(b))
```

**(b)**

```python
row = [0, 0]
t = [row, row[:], row]
t[0][0] = 1
t[1][1] = 2
row = [9, 9]
t[2][1] = 3
print(t)
```

**(c)**

```python
x = 10

def f(y):
    return x + y

def g(x):
    x = x * 2
    return f(x)

print(g(3), x)
```

**(d)**

```python
d = {}
for w in "to make it to sea".split():
    d[len(w)] = d.get(len(w), "") + w[0]
print(d)
```

**(e)**

```python
r = []
for i in range(1, 5):
    for j in range(i):
        if (i + j) % 3 == 0:
            break
        r.append(i * 10 + j)
print(r)
```

## También aparece como

- También aparece como: Examen parcial Versión B, curso 2026-2027, ejercicio 4; Examen parcial Versión C, curso 2026-2027, ejercicio 5; Examen parcial Versión D, curso 2026-2027, ejercicio 7 (enunciado idéntico en las cuatro versiones; cambia solo el orden de las preguntas dentro del examen).
- Aparición relacionada: la hoja de ejercicios de traza con diccionarios (fuente pe_tc_59_voyu.md) trae en su pregunta 3, inciso (b), un programa casi idéntico al inciso (a) de esta pregunta (`actualizar` en vez de `add_one`, con la misma idea de copiar el diccionario antes de modificarlo); está en PROG-EX-DIC-06.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
