---
id: PROG-REC-E08
asignatura: Programación
tema: Recursión
subtema: Recursión de cola y conversión a ciclo
dificultad: alta
peso_examen: 3
tipo: Implementación recursiva
fuente: Libro, cap. 8 «Estrategias de solución y recursividad — Recursión», ejercicio 8
evaluacion_viernes: si
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 8 «Estrategias de solución y recursividad — Recursión», ejercicio 8: suma de lista de cola, su ciclo y el millón de elementos

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Estrategias de solución y recursividad — Recursión. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Escribe una versión de `suma(lista)` que sea de cola, con un acumulador y un índice en lugar de rebanadas. Conviértela en un ciclo. ¿Cuál de las tres versiones puede sumar una lista de un millón de elementos?

## Contexto del capítulo

```python
def suma(lista):
    if len(lista) == 0:
        return 0
    return lista[0] + suma(lista[1:])
```

## También aparece como

- Repaso 2026-11-19 (fuentes/repaso-2026-11-19.md), ejercicio 2: «Dada una lista de enteros devolver la suma de sus elementos usando recursividad de cola y sin usar slices». Es el mismo ejercicio que esta nota: la versión de cola con acumulador e índice en lugar de rebanadas (slices); el repaso no pide la conversión a ciclo ni la pregunta del millón de elementos. Material de repaso directo para la evaluación de recursividad del viernes 2026-11-27: esta nota ya llevaba evaluacion_viernes: si y lo mantiene.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
