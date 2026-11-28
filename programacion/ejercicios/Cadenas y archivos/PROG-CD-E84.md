---
id: PROG-CD-E84
asignatura: Programación
tema: Cadenas y archivos
subtema: Cifrado César
dificultad: media
peso_examen: 3
tipo: Ejercicio de examen
fuente: Prueba parcial, repo matcom/programming-for-data-science (curso 2023-2024)
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Prueba parcial (Ciencia de Datos): Cifrado César: encrypt y decrypt

Referencia: notebook «cesar-encryption-partial-test.ipynb» (tests) del repositorio matcom/programming-for-data-science, curso 2023-2024: «Prueba de Control Parcial — Cifrando como el César». Enunciado completo en esta nota, extraído del notebook original.

En esta prueba, implementarás el cifrado César, un tipo de cifrado de sustitución simple en el que cada letra del mensaje original se reemplaza por otra letra a una distancia fija en el abecedario. Para este ejercicio, se debe utilizar el abecedario inglés en mayúsculas y sin incluir caracteres especiales o números.

El desplazamiento es hacia la derecha y es cíclico, lo que significa que después de la última letra del abecedario (Z), vuelve a la primera (A).

Instrucciones:

- Escribe una función `encrypt` que tome dos argumentos: un mensaje en texto plano y un número entero (llave) que indica cuántas posiciones en el abecedario se desplazará cada letra. La función debe devolver el mensaje cifrado aplicando el cifrado César. Si el mensaje contiene caracteres que no sean letras mayúsculas, simplemente se deben dejar sin modificar.

- Escribe una función `decrypt` que tome dos argumentos: un mensaje cifrado y la llave utilizada para cifrarlo. La función debe devolver el mensaje original en texto plano.

```python
import string

ALPHABET = list(string.ascii_uppercase)

def encrypt(message, key):
    pass  # Implementar la función aquí

def decrypt(message, key):
    pass  # Implementar la función aquí
```

Ejemplos de uso y resultados esperados:

- Ejemplo 1: `encrypt("HELLO", 3)` debe dar `"KHOOR"` y `decrypt("KHOOR", 3)` debe dar `"HELLO"`.
- Ejemplo 2: `encrypt("PYTHON", 7)` debe dar `"WFAEQT"` y `decrypt("WFAEQT", 7)` debe dar `"PYTHON"`.
- Ejemplo 3: `encrypt("CESAR", 10)` debe dar `"MIKSB"` y `decrypt("MIKSB", 10)` debe dar `"CESAR"`.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
