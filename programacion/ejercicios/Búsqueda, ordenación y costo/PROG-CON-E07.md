---
id: PROG-CON-E07
asignatura: Programación
tema: Búsqueda, ordenación y costo
subtema: Selección y mediana
dificultad: media
peso_examen: 2
tipo: Problema de concurso
fuente: "Concurso de Programación C-121 (Conquest), problema 7"
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Concurso C-121, problema 7: Los k Elementos Más Fuertes del Array

Referencia: enunciado completo en esta nota, tomado de Conquest.md, el archivo del concurso (31 de octubre de 2025).

Dado un arreglo `arr` y un entero `k`:

- Se dice que `arr[i]` es más fuerte que `arr[j]` si \(|arr[i] - m| > |arr[j] - m|\), donde \(m\) es el centro del arreglo.
- Si \(|arr[i] - m| = |arr[j] - m|\), entonces `arr[i]` es más fuerte si `arr[i] > arr[j]`.

Devuelve una lista con los `k` valores más fuertes en cualquier orden.

**Centro del arreglo**:
- Si \(n\) es la longitud de `arr`, el centro es el elemento en la posición \(\left\lfloor \frac{n - 1}{2} \right\rfloor\) del arreglo ordenado.


```py
    def getStrongest(self, arr: List[int], k: int) -> List[int]:
        # Code here
        pass
    Input: arr = [1,2,3,4,5], k = 2
    Output: [5,1]

    Input: arr = [1,1,3,5,5], k = 2
    Output: [5,5]

    Input: arr = [6,7,11,7,6,8], k = 5
    Output: [11,8,6,6,7]
```

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
