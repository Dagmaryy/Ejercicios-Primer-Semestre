---
id: PROG-CD-E80
asignatura: Programación
tema: Listas
subtema: Búsqueda de parejas en listas
dificultad: alta
peso_examen: 2
tipo: Implementación de función
fuente: Ejercicios de Estudio, repo matcom/programming-for-data-science (curso 2023-2024)
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Ejercicios de Estudio, sección «Leveling Up», ejercicio 2: encontrar_parejas_primos: parejas de primos con producto menor o igual que n

Referencia: notebook «study-exercises.ipynb» (extra) del repositorio matcom/programming-for-data-science, curso 2023-2024, sección «Leveling Up», ejercicio 2. Enunciado completo en esta nota, extraído del notebook original.

Dado un número entero positivo n y una lista de números a: crea una función llamada encontrar_parejas_primos que encuentre todas las parejas (x, y) de números de la lista que son primos a cuyo producto es un número menor o igual a n. La función debe devolver una lista de tuplas donde cada tupla representa una pareja (x, y) no repetidas (o sea si ya devolvió 1,2 no devuelva 2,1) cuyo producto es un número menor o igual a n. Si no hay parejas que cumplan esta condición, la función debe devolver una lista vacía. Si la lista a está vacía, la función también debe devolver una lista vacía.

Para resolver este ejercicio, puedes utilizar el código del ejercicio anterior para detectar números primos. Además, deberás recorrer la lista de números a utilizando bucles y condicionales, y también deberás utilizar funciones para encontrar parejas de números cuyo producto sea un número primo.

```python
def es_primo(num):
    pass #your code goes here

def encontrar_parejas_primos(n, a):
    pass #your code goes here

# TESTER
n = 10
a = [2, 3, 4, 5]
Output = []

n = 20
a = [2, 3, 4, 5]
Output = [(2, 3), (2,5), (3,5)]

n = 100
a = [2, 5, 9, 13, 24, 35, 44, 51, 63, 78, 83, 91]
Output = [(2, 5), (2, 13), (5, 13),(2, 83), (5, 83), (13, 83)]
```

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
