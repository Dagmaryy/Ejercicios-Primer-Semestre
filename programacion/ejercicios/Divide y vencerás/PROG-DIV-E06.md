---
id: PROG-DIV-E06
asignatura: Programación
tema: Divide y vencerás
subtema: Mezcla y ordenación por mezcla
dificultad: media
peso_examen: 2
tipo: Aplicación de algoritmo
fuente: Libro, cap. 9 «Divide y vencerás», ejercicio 6
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Libro, cap. 9 «Divide y vencerás», ejercicio 6: Ordenar las parejas (palabra, veces) del Quijote por mezcla

Referencia: libro «Programación: Del primer programa a divide y vencerás» (MATCOM, Universidad de La Habana), Divide y vencerás. Enunciado completo en esta nota, transcrito del PDF original (fuentes/programacion.pdf).

Usa `ordenar_mezcla` para ordenar las parejas `(palabra, veces)` del Quijote de la capítulo 7 de más a menos frecuente. Tienes que cambiar la comparación en `mezclar`. Comprueba que las palabras con el mismo conteo quedan en el mismo orden que con la inserción del capítulo 7.

## Contexto del capítulo

```python
def mezclar(a, b):
    """Recibe dos listas ordenadas y devuelve una lista ordenada con todos sus elementos."""
    resultado = []
    # el de arriba de cada montón
    i, j = 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            resultado.append(a[i])
            i += 1
        else:
            resultado.append(b[j])
            j += 1
    # lo que quede de a, que ya está ordenado
    resultado.extend(a[i:])
    # o lo que quede de b; uno de los dos está vacío
    resultado.extend(b[j:])
    return resultado
```

```python
def ordenar_mezcla(lista):
    """Devuelve una lista nueva con los elementos de lista, ordenados."""
    if len(lista) <= 1:
        return list(lista)
    medio = len(lista) // 2
    izquierda = ordenar_mezcla(lista[:medio])
    derecha = ordenar_mezcla(lista[medio:])
    return mezclar(izquierda, derecha)
```

## También aparece como

- Conferencia 10 «Divide y vencerás» (fuentes/conferencia-10-divide-y-venceras.html), sección «Ejercicios · están completos en el libro» («Para la clase práctica»), ejercicio 6 de la conferencia: aparece en versión resumida y la propia conferencia remite al libro para el enunciado completo, que es el de esta nota (cap. 9). Ojo: la Conferencia 10 corresponde al cap. 9 del libro, no al cap. 10.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
