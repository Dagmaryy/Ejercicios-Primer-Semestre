---
id: PROG-REC-E122
asignatura: Programación
tema: Recursión
subtema: Divide y vencerás recursivo
dificultad: media
peso_examen: 1
tipo: Función recursiva y análisis de complejidad
fuente: Clase práctica: recursividad y complejidad (Programación, MATCOM, curso 2026-2027), ejercicio 19
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Clase práctica de recursividad y complejidad, ejercicio 19: pow_mod: potencia modular sin calcular dos veces lo mismo

Referencia: «Clase práctica: recursividad y complejidad», Programación, Ciencia de la Computación, MATCOM, Universidad de La Habana, curso 2026-2027. Enunciado completo en esta nota, transcrito del PDF original (fuentes/CP-recursion_25_arse.pdf).

Esta función calcula a^n mód m:

```python
def pow_mod_slow(a, n, m):
    if n == 0:
        return 1 % m
    half = n // 2
    result = pow_mod_slow(a, half, m) * pow_mod_slow(a, half, m) % m
    if n % 2 == 1:
        result = result * a % m
    return result
```

Escribe pow_mod(a, n, m) que calcule lo mismo sin calcular dos veces lo mismo.
Ejemplo: pow_mod(3, 200, 13) devuelve 9 y pow_mod(2, 10**18, 1000000007) devuelve 719476260.

(a) Calcula la complejidad temporal de tu solución con el árbol de recursión.

Hint: se puede hacer mejor que O(n).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
