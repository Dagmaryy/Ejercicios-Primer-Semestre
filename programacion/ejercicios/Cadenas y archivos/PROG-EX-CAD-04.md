---
id: PROG-EX-CAD-04
asignatura: Programación
tema: Cadenas y archivos
subtema: Aritmética y conversión con cadenas
dificultad: alta
peso_examen: 3
tipo: Problema de examen
fuente: Examen iterativo: Sistemas de Numeración
evaluacion_viernes: no
dominio: 0
intentos: 0
fallos: 0
causa_error: 
ultimo_intento: 
proximo_repaso: 
---

# Examen iterativo: Sistemas de Numeración: Sistemas de Numeración

Referencia: enunciado de examen iterativo «Sistemas de Numeración» (archivo examenes-iterativos/Sistemas de Numeración.pdf). Enunciado completo en esta nota, extraído del PDF original. El enunciado original está en C#; el ejercicio se resuelve con lo aprendido en la asignatura. Las figuras del PDF no se reproducen en texto: consúltalas en el PDF si el enunciado las menciona.

(este enunciado tiene 2 (dos) páginas)
Sistemas de Numeración
Un sistema de numeración está definido por una secuencia (ordenada) de n símbolos s0, s1,…, sn-1 a los
cuales se les asocia los valores de 0 a n-1 respectivamente. El sistema decimal (de base diez), que es el
que más comúnmente utilizamos, está constituido por diez símbolos: '0', '1', '2', '3', '4', '5', '6', '7', '8', y
'9' que corresponden en este caso a los valores enteros 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 respectivamente. En este
sistema la secuencia 475 expresa al número cuatrocientos setenta y cinco, resultante de multiplicar 4
por 102+ 7 por 101+ 5 por 100.
Si el sistema estuviese constituido por los tres símbolos 'a', 'b', 'c' (que se asocian a los valores enteros 0,
1 y 2 respectivamente) entonces la secuencia baac denotaría al número cuyo valor es  1 * 33 + 0 * 32 +
0 * 31 + 2 * 30, es decir, el 29 en el sistema decimal.
En general,  en un sistema con n símbolos s0, s1,…, sn-1, si un símbolo si ocupa la k-ésima posición de
derecha a izquierda en un número, entonces aporta una cantidad i * nk-1 al valor total del número.
Implemente una biblioteca de clases de nombre SistemasNumeracion (al compilarse debe producir un
ensamblado SistemasNumeracion.dll) con el siguiente método:
namespace SistemasNumeracion
{
    public class Examen
    {
        public static int ParseInt(string numero, char[] digitosBase)
        {
            // aquí va su código...
        }
    }
}
 que a partir de una secuencia expresada por el string numero y la base representada por el array
digitosBase, devuelva el valor de tipo int correspondiente a ese número según la base. Los
caracteres que constituyen los dígitos de la base aparecerán en el array digitosBase en orden
creciente de valor: el primero es el que vale 0 y el último es el de máximo valor.

De acuerdo con el ejemplo anterior, si se invoca:
ParseInt("baac", new char[]{'a', 'b', c'})
se debe devolver el valor entero 29.
Aclaraciones:

Al evaluar su método, la cadena numero siempre va a ser distinta de null, de longitud mayor o
igual a 1 y todos sus caracteres pertenecerán al array digitosBase.

Se garantiza que el array digitosBase siempre será no nulo, de longitud mayor o igual que 2 y
no contendrá caracteres repetidos.

(este enunciado tiene 2 (dos) páginas)

En el caso de los caracteres alfabéticos se hará distinción entre mayúsculas y minúsculas, es
decir, el carácter 'x' es totalmente distinto del 'X' y pueden aparecer ambos en una misma base,
en un mismo número, etc.

## También aparece como
- Repositorio programacion-matcom-25-26 (curso 2025-2026, CC), Pruebas/1er Tc/Otros años/Sistemas de Numeración.pdf: mismo ejercicio.
- CP 6 «May the for be with you», curso 2024-2025 (archivo cp6): mismo ejercicio (inciso a).

## Registro

- Resultado:
- Dominio tras el intento (0-3):
- Causa del error, si hubo (concepto, procedimiento, prerequisito, código, interpretación, descuido, tiempo):
