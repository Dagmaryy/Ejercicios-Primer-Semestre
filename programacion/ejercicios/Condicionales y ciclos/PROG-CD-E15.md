---
id: PROG-CD-E15
asignatura: Programación
tema: Condicionales y ciclos
subtema: Condicionales
dificultad: baja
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

# Clase Práctica 2, sección «Vamos a bifurcar», ejercicio 2: ¿Es un año bisiesto?

Referencia: notebook «02-practical-class.ipynb» del repositorio matcom/programming-for-data-science, curso 2023-2024, sección «Vamos a bifurcar», ejercicio 2. Enunciado completo en esta nota, extraído del notebook original.

Modifique el siguiente código para determinar si el año es bisiesto o no. ¿Hay alguna condición faltante?

```python
year = int(input("Ingrese un año:"))

if year % 4 == 0 and year % 100 != 0: # hay alguna condición faltante?
    print(f"{year} es un año bisiesto")
else:
    print(f"{year} NO es un año bisiesto")
```

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
