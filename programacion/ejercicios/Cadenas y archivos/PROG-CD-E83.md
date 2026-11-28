---
id: PROG-CD-E83
asignatura: Programación
tema: Cadenas y archivos
subtema: Transformación y ordenación de textos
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

# Ejercicios de Estudio, sección «Leveling Up», ejercicio 5: FINAL BOSS: orden_num_letra

Referencia: notebook «study-exercises.ipynb» (extra) del repositorio matcom/programming-for-data-science, curso 2023-2024, sección «Leveling Up», ejercicio 5. Enunciado completo en esta nota, extraído del notebook original.

Cree una función llamada orden_num_letra que recibe un texto que contiene números y palabras separados por espacios y devuelva el texto con las siguientes modificaciones: 1. Todas las palabras deben ser invertidas. 2. El texto se va a ordenar de tal forma que, todos los números que sean <= que el len de una palabra deben estar ubicados antes que ella y los que son > que el len de la misma deben estar ubicados después, si dos palabras tienen el mismo len, deben ser ordenadas alfabéticamente según la palabra original (si yo tengo hole y hola, yo ubico primero hola y hole, y las devuelvo en orden inverso, aloh y eloh) y los números en orden creciente.

```python
def orden_num_letra(text):
    pass #your code goes here

#TESTER
text = "3 hola 2 yo 1 6 5 "
Output = "1 2 oy 3 aloh 5 6 "

text = "8 5 orrac ellob 2 dia 3 ozreumla 7 rop rovaf 4 nu 4 odaborpa 1"
output = "1 2 3 dia por 4 4 bello carro 5 favor 7 8 almuerzo aprobado"

test = "oy radorpa rop oreiuq rovaf"
output = "yo por favor quiero aprobar"
```

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
