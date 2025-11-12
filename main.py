#!/usr/bin/env python3
"""
main.py - Generador de contraseñas seguro para el proyecto kodland

Autor: aaronmongiel
Descripción:
  Script CLI para generar contraseñas aleatorias usando el módulo `secrets`
  (generador criptográficamente seguro). Soporta especificar longitud,
  cantidad y opción de excluir símbolos.
"""

from __future__ import annotations

import argparse
import secrets
import string
import sys

def generar_contrasena(longitud: int, incluir_simbolos: bool = True) -> str:
    """Genera una contraseña segura de la longitud dada.
    
    Args:
        longitud: Longitud deseada de la contraseña (debe ser > 0).
        incluir_simbolos: Si es True, añade símbolos al conjunto de caracteres.

    Returns:
        Una contraseña aleatoria como cadena.
    """
    if longitud <= 0:
        raise ValueError("La longitud debe ser un entero positivo")

    caracteres = string.ascii_letters + string.digits
    if incluir_simbolos:
        # Conjunto de símbolos limitado a caracteres típicos seguros en la mayoría de sistemas
        caracteres += "!@#$%^&*()-_=+[]{};:,.<>?/"

    # Uso de secrets.choice para seguridad criptográfica
    return "".join(secrets.choice(caracteres) for _ in range(longitud))

def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generador de contraseñas seguro"
    )
    parser.add_argument(
        "-l", "--length", type=int, default=16,
        help="Longitud de la contraseña (por defecto: 16)"
    )
    parser.add_argument(
        "-c", "--count", type=int, default=1,
        help="Número de contraseñas a generar (por defecto: 1)"
    )
    parser.add_argument(
        "--no-symbols", action="store_true",
        help="Excluir símbolos (usar solo letras y dígitos)"
    )
    return parser.parse_args(argv)

def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    if args.length <= 0:
        print("Error: la longitud debe ser un entero positivo.", file=sys.stderr)
        return 2
    if args.count <= 0:
        print("Error: la cantidad debe ser un entero positivo.", file=sys.stderr)
        return 2

    for i in range(args.count):
        pwd = generar_contrasena(args.length, incluir_simbolos=not args.no_symbols)
        print(pwd)

    return 0

if __name__ == "__main__":
    raise SystemExit(main())