---
id: PROG-CD-E78
asignatura: Programación
tema: Funciones
subtema: Lectura y análisis de código
dificultad: media
peso_examen: 2
tipo: Análisis de código
fuente: Ejercicios de Estudio, repo matcom/programming-for-data-science (curso 2023-2024)
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Ejercicios de Estudio, sección «What's this function for?»: ¿Para qué sirve cada función?

Referencia: notebook «study-exercises.ipynb» (extra) del repositorio matcom/programming-for-data-science, curso 2023-2024, sección «What's this function for?». Enunciado completo en esta nota, extraído del notebook original.

¿Para qué sirve cada una de las siguientes funciones? Explique qué devuelve cada una a partir de sus argumentos.

```python
def func1(cadena):
    resultado = ""
    for i in range(len(cadena)-1, -1, -1):
        resultado += cadena[i]
    return resultado
```

```python
def func2(lista):
    resultado = []
    for i in range(len(lista)):
        if lista[i] % 2 == 0:
            resultado.append(lista[i])
    return resultado
```

```python
def func3(cadena):
    resultado = ""
    for i in range(len(cadena)):
        if i % 2 == 0:
            resultado += cadena[i]
    return resultado
```

```python
def func4(lista):
    resultado = []
    for i in range(len(lista)):
        if i % 2 == 0:
            resultado.append(lista[i])
        else:
            resultado.append(lista[i-1] + lista[i])
    return resultado
```

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
