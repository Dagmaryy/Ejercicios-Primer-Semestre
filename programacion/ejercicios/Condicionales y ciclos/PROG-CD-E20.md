---
id: PROG-CD-E20
asignatura: Programación
tema: Condicionales y ciclos
subtema: Condicionales
dificultad: media
peso_examen: 2
tipo: Completar código
fuente: Clase Práctica 2, repo matcom/programming-for-data-science (curso 2023-2024)
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Clase Práctica 2, sección «Vamos a bifurcar», ejercicio 7: Piedra, papel o tijera

Referencia: notebook «02-practical-class.ipynb» del repositorio matcom/programming-for-data-science, curso 2023-2024, sección «Vamos a bifurcar», ejercicio 7. Enunciado completo en esta nota, extraído del notebook original.

Complete el siguiente programa que simula el juego "Piedra, papel o tijera" entre el usuario y la computadora. El programa debe pedir al usuario que elija su opción (piedra, papel o tijera), generar aleatoriamente la opción de la computadora y mostrar quién ganó (o si hubo un empate).

```python
from random import choice

options = ["piedra", "papel", "tijera"]

player = input("Elija piedra, papel o tijera:")
computer = choice(options)

if player == computer:
      print("Empate")
elif player == "piedra":
    if computer == "papel":
        print("La computadora gana")
    else:
        print("El jugador gana")
# su código va aquí
```

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
