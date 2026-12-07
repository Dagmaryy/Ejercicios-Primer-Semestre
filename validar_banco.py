#!/usr/bin/env python3
"""
validar_banco.py — Validación automática del banco de ejercicios.

Revisa que cada nota de ejercicio (.md con frontmatter YAML) tenga sus campos,
que no haya IDs duplicados y que no haya enlaces internos rotos.

Uso:
    python3 validar_banco.py [carpeta_del_banco]

Si no se pasa carpeta, usa la carpeta actual.
Ejemplo:
    python3 validar_banco.py Ejercicios-Primer-Semestre

No necesita instalar nada: solo usa la biblioteca estándar de Python.

Códigos de salida:
    0 = todo bien (o solo avisos)
    1 = hay errores
"""

import os
import re
import sys

# Campos que toda nota de ejercicio debe tener y no pueden estar vacíos.
CAMPOS_OBLIGATORIOS = ["id", "asignatura", "tema", "dificultad", "tipo", "fuente"]

# Campos que deben estar presentes (pueden ser 0 o vacíos, pero la clave debe existir).
CAMPOS_PRESENTES = [
    "subtema",
    "peso_examen",
    "evaluacion_viernes",
    "dominio",
    "intentos",
    "fallos",
]

DIFICULTADES_VALIDAS = {"baja", "media", "alta"}
EVALUACION_VALIDAS = {"si", "no"}

# Archivos que no son notas de ejercicio y se saltan aunque tengan frontmatter.
ARCHIVOS_SALTAR = {"PLANTILLA-EJERCICIO.md", "INDICE.md", "README.md", "CONTRIBUTING.md"}

# Patrón para enlaces markdown: [texto](destino)
PATRON_ENLACE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")


def leer_frontmatter(texto):
    """Devuelve (dict_con_campos, resto_del_texto) o (None, texto) si no hay frontmatter.

    Parser mínimo para líneas `clave: valor`. No necesita PyYAML.
    """
    if not texto.startswith("---"):
        return None, texto
    partes = texto.split("---", 2)
    if len(partes) < 3:
        return None, texto
    bloque = partes[1]
    campos = {}
    for linea in bloque.splitlines():
        linea = linea.strip()
        if not linea or linea.startswith("#"):
            continue
        if ":" not in linea:
            continue
        clave, _, valor = linea.partition(":")
        campos[clave.strip()] = valor.strip()
    return campos, partes[2]


def es_enlace_externo(destino):
    return (
        destino.startswith("http://")
        or destino.startswith("https://")
        or destino.startswith("mailto:")
        or destino.startswith("#")
    )


def revisar_enlaces(ruta_archivo, texto, errores, avisos):
    """Revisa enlaces internos .md: el archivo destino debe existir."""
    carpeta = os.path.dirname(ruta_archivo)
    for destino in PATRON_ENLACE.findall(texto):
        if es_enlace_externo(destino):
            continue
        # Quita ancla (#seccion) para revisar solo la ruta.
        ruta_destino = destino.split("#", 1)[0]
        if not ruta_destino:
            continue
        if ruta_destino.endswith(".md"):
            completa = os.path.normpath(os.path.join(carpeta, ruta_destino))
            if not os.path.isfile(completa):
                errores.append(f"enlace roto a '{destino}'")
        # Otros archivos locales (pdf, imágenes) solo se avisan si la ruta
        # parece local y no existe; no es error porque pueden vivir fuera del repo.
        elif not ruta_destino.startswith("/") and "://" not in ruta_destino:
            completa = os.path.normpath(os.path.join(carpeta, ruta_destino))
            if not os.path.isfile(completa):
                avisos.append(f"enlace a archivo local no encontrado: '{destino}'")


def revisar_nota(ruta_archivo, errores_por_archivo, avisos_por_archivo, ids_vistos):
    """Revisa una nota y acumula sus errores y avisos."""
    errores = []
    avisos = []
    try:
        with open(ruta_archivo, encoding="utf-8") as f:
            texto = f.read()
    except (OSError, UnicodeDecodeError) as exc:
        errores.append(f"no se pudo leer el archivo: {exc}")
        errores_por_archivo[ruta_archivo] = errores
        return

    campos, cuerpo = leer_frontmatter(texto)
    if campos is None:
        # Sin frontmatter: no es una nota de ejercicio, se salta.
        return

    # 1. Campos obligatorios presentes y no vacíos.
    for campo in CAMPOS_OBLIGATORIOS:
        if campo not in campos:
            errores.append(f"falta el campo '{campo}'")
        elif campos[campo] == "":
            errores.append(f"el campo '{campo}' está vacío")

    # 2. Campos que deben existir (aunque valgan 0 o estén vacíos).
    for campo in CAMPOS_PRESENTES:
        if campo not in campos:
            errores.append(f"falta el campo '{campo}'")

    # 3. Valores con formato esperado.
    if "dificultad" in campos and campos["dificultad"]:
        if campos["dificultad"] not in DIFICULTADES_VALIDAS:
            errores.append(
                f"dificultad '{campos['dificultad']}' no válida "
                f"(debe ser baja, media o alta)"
            )
    if "evaluacion_viernes" in campos and campos["evaluacion_viernes"]:
        if campos["evaluacion_viernes"] not in EVALUACION_VALIDAS:
            errores.append(
                f"evaluacion_viernes '{campos['evaluacion_viernes']}' "
                f"no válido (debe ser si o no)"
            )
    if "dominio" in campos and campos["dominio"] != "":
        try:
            dominio = int(campos["dominio"])
            if dominio < 0 or dominio > 3:
                errores.append(f"dominio {dominio} fuera de rango (0-3)")
        except ValueError:
            errores.append(f"dominio '{campos['dominio']}' no es un número")
    for campo in ("intentos", "fallos", "peso_examen"):
        if campo in campos and campos[campo] != "":
            try:
                valor = int(campos[campo])
                if valor < 0:
                    errores.append(f"{campo} {valor} no puede ser negativo")
            except ValueError:
                errores.append(f"{campo} '{campos[campo]}' no es un número")

    # 4. ID duplicado.
    id_nota = campos.get("id", "")
    if id_nota:
        if id_nota in ids_vistos:
            errores.append(
                f"id duplicado '{id_nota}' (también en {ids_vistos[id_nota]})"
            )
        else:
            ids_vistos[id_nota] = ruta_archivo

    # 5. Sección Registro (la plantilla la exige).
    if "## Registro" not in cuerpo:
        avisos.append("falta la sección '## Registro'")

    # 6. Enlaces internos.
    revisar_enlaces(ruta_archivo, texto, errores, avisos)

    if errores:
        errores_por_archivo[ruta_archivo] = errores
    if avisos:
        avisos_por_archivo[ruta_archivo] = avisos


def main():
    raiz = sys.argv[1] if len(sys.argv) > 1 else "."
    if not os.path.isdir(raiz):
        print(f"Error: '{raiz}' no es una carpeta.")
        return 1

    errores_por_archivo = {}
    avisos_por_archivo = {}
    ids_vistos = {}
    total_notas = 0
    total_archivos = 0

    for carpeta, _subdirs, archivos in os.walk(raiz):
        # Salta carpetas ocultas (.git, etc.).
        _subdirs[:] = [d for d in _subdirs if not d.startswith(".")]
        for nombre in sorted(archivos):
            if not nombre.endswith(".md"):
                continue
            total_archivos += 1
            if nombre in ARCHIVOS_SALTAR:
                continue
            ruta = os.path.join(carpeta, nombre)
            antes = len(errores_por_archivo) + len(avisos_por_archivo)
            revisar_nota(ruta, errores_por_archivo, avisos_por_archivo, ids_vistos)
            # Cuenta como nota si tenía frontmatter (se revisó algo).
            with open(ruta, encoding="utf-8") as f:
                if f.read(3) == "---":
                    total_notas += 1

    print(f"Archivos .md revisados: {total_archivos}")
    print(f"Notas de ejercicio: {total_notas}")
    print(f"IDs únicos: {len(ids_vistos)}")
    print()

    if errores_por_archivo:
        print(f"ERRORES ({sum(len(v) for v in errores_por_archivo.values())}):")
        for ruta in sorted(errores_por_archivo):
            print(f"  {ruta}")
            for err in errores_por_archivo[ruta]:
                print(f"    - {err}")
        print()

    if avisos_por_archivo:
        print(f"AVISOS ({sum(len(v) for v in avisos_por_archivo.values())}):")
        for ruta in sorted(avisos_por_archivo):
            print(f"  {ruta}")
            for aviso in avisos_por_archivo[ruta]:
                print(f"    - {aviso}")
        print()

    if not errores_por_archivo and not avisos_por_archivo:
        print("Todo bien, sin errores ni avisos.")
        return 0
    if not errores_por_archivo:
        print("Sin errores (solo avisos).")
        return 0
    print("Hay errores que corregir.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
