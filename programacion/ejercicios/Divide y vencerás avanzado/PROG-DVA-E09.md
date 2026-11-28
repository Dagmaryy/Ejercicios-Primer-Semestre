---
id: PROG-DVA-E09
asignatura: Programación
tema: Divide y vencerás avanzado
subtema: Potencia rápida
dificultad: alta
peso_examen: 3
tipo: Implementación divide y vencerás
fuente: Repaso 2026-11-19, ejercicio 3 (Ejercicios por D&C)
evaluacion_viernes: si
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Repaso 2026-11-19, ejercicio 3 (Ejercicios por D&C): potencia(a, b) por divide y vencerás, con b significativamente grande

Referencia: repaso del 19 de noviembre de 2026 (fuentes/repaso-2026-11-19.md), sección «Ejercicios por D&C». Material de repaso directo para la evaluación del viernes 2026-11-27. Enunciado completo en esta nota, transcrito de la fuente.

Dados dos enteros a y b, calcule (a^b). El exponente b puede ser significativamente grande.

Decisión del cruce: es un ejercicio nuevo, distinto de los de potencia que ya estaban. No es PROG-REC-E01 (potencia lineal a^n = a · a^(n-1), con versión de cola y con ciclo), ni PROG-DVA-E04 (la misma potencia rápida pero SIN recursión, mirando los bits del exponente), ni PROG-DVA-E05 (aplicación de potencia_resto a los últimos cuatro dígitos). Aquí se pide la potencia rápida recursiva por divide y vencerás: partir el exponente, calcular una sola vez potencia(a, b//2), guardarla y elevarla al cuadrado (por a si b es impar), como se desarrolla en el texto del libro, cap. 10, §4 «La potencia rápida», pp. 150-152, donde aparece en la teoría y no como ejercicio de cierre.

## También aparece como

- CP1 del 2do semestre «Divide y vencerás», curso 2024-2025: mismo ejercicio.

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
