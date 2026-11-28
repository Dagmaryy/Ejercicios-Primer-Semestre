---
id: PROG-COND-E07
asignatura: Programación
tema: Condicionales y ciclos
subtema: Predicción de salida
dificultad: media
peso_examen: 2
tipo: Predicción de salida
fuente: Libro, cap. 2 «Condicionales y ciclos», ejercicio 7
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 2 «Condicionales y ciclos», ejercicio 7: Qué imprimen tres programas: ciclos anidados e if/elif

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Condicionales y ciclos. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Sin ejecutarlos, di qué imprime cada uno de estos tres programas. Después compruébalo.

(a)

```python
for i in range(3):
    for j in range(3):
        if i == j:
            print(i, j)
```

(b)

```python
n = 0
while n < 5:
    n += 2
print(n)
```

(c)

```python
x = 5
if x > 0:
    print("positivo")
if x > 3:
    print("mayor que tres")
else:
    print("otro")
```

El tercero es el interesante: cámbiale el segundo `if` por un `elif` y explica por qué la salida cambia.

## También aparece como

- Lista adicional 2026-11-21, ejercicio nº 13.
- Conferencia 2 «Condicionales y ciclos» (fuentes/notas-d.pdf), sección «Ejercicios», ejercicio 7 de la conferencia: el enunciado coincide con el de esta nota (es el mismo ejercicio del libro).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
