---
id: PROG-DVA-E12
asignatura: Programación
tema: Divide y vencerás avanzado
subtema: Viajes mínimos de nivelación con intervalos
dificultad: alta
peso_examen: 2
tipo: Implementación divide y vencerás
fuente: Enunciado «Nivelando Terrenos» (nivelando_terrenos_69_eheb.md)
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Nivelando Terrenos: menor cantidad de viajes para nivelar una parcela

Referencia: enunciado «Nivelando Terrenos» (archivo nivelando_terrenos_69_eheb.md). Enunciado completo en esta nota, transcrito del original.

## Nivelando Terrenos

La empresa constructora "Build & Run" necesita nivelar parcelas de terreno con la menor cantidad de viajes posible usando una máquina niveladora con brazos ajustables.

Una parcela de longitud `N` se representa como una lista de enteros positivos `parcela`, donde `parcela[k]` es la altura de la celda `k`.

La máquina puede abarcar un intervalo de celdas `[i, j]` con `0 <= i <= j < N` y realizar un viaje que **carga y descarga una unidad de tierra en cada celda del intervalo**. Puede repetir este proceso hasta nivelar la parcela.

No hay restricciones sobre `N` ni sobre la longitud de los brazos: pueden abarcar cualquier intervalo válido.

El objetivo es calcular la **menor cantidad de viajes** necesarios para nivelar la parcela.

### Lo que debes implementar

Debes crear un archivo llamado `constructora.py` con la siguiente función:

```python
def min_nivelar_parcela(parcela: list[int]) -> int:
    pass # Elimina esta línea y escribe tu código aquí
```

### Reglas

- No cambies el nombre de la función: debe ser exactamente `min_nivelar_parcela`.
- La función recibe una lista de enteros positivos y retorna un entero.
- No debes leer datos con `input()` ni imprimir resultados con `print()`.
- La función solo debe **retornar** la cantidad mínima de viajes.
- Puedes agregar funciones auxiliares en el mismo archivo si lo necesitas.
- `parcela` nunca será `None`.

## Ejemplos

```python
min_nivelar_parcela([1, 1, 2, 3, 2, 2])        # devuelve 3
min_nivelar_parcela([2, 2, 4, 3, 4, 1, 1])     # devuelve 6
min_nivelar_parcela([3, 3, 3, 3])              # devuelve 0
min_nivelar_parcela([1, 1, 1, 2, 2, 1, 1, 2])  # devuelve 2
```

### Nota importante

Los ejemplos anteriores son solo casos de prueba de referencia. Obtener resultados correctos en ellos no garantiza que la solución sea correcta para todos los casos. Debes probar con otros casos que consideres convenientes.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
