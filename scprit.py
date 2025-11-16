#!/usr/bin/env python3
"""
rename_whatsapp.py

Renombra archivos que empiezan por "WhatsApp" (case-insensitive) en un directorio
a una numeración secuencial empezando en 4 (preserva la extensión).

Uso:
    python rename_whatsapp.py               # dry-run en el directorio actual
    python rename_whatsapp.py -d /ruta/a/dir --apply   # aplica los cambios
"""

import argparse
import os
from pathlib import Path
import sys

IMAGE_EXTS = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.heic', '.bmp', '.tiff', '.svg'}

def find_whatsapp_files(directory: Path):
    files = []
    for p in directory.iterdir():
        if p.is_file():
            name_lower = p.name.lower()
            if name_lower.startswith('whatsapp'):
                # opcional: limitar a imágenes por extensión
                if p.suffix.lower() in IMAGE_EXTS:
                    files.append(p)
                else:
                    # Si quieres incluir todos los archivos que empiecen por WhatsApp,
                    # comenta la línea anterior y descomenta la siguiente:
                    # files.append(p)
                    pass
    # ordenar por fecha de modificación (más antigua primero) para mantener orden cronológico
    files.sort(key=lambda p: p.stat().st_mtime)
    return files

def safe_rename_mapping(files, start=4, directory: Path = Path('.')):
    mapping = {}
    n = start
    for f in files:
        ext = f.suffix  # incluye el punto, ejemplo '.jpg'
        # buscar el siguiente número disponible (evita sobrescribir archivos existentes)
        while True:
            candidate = directory / f"{n}{ext}"
            # si candidate no existe, o es el mismo archivo (misma ruta), lo usamos
            if not candidate.exists() or candidate.samefile(f):
                break
            n += 1
        mapping[f] = candidate
        n += 1
    return mapping

def perform_renames(mapping, apply=False):
    if not mapping:
        print("No hay archivos que renombrar.")
        return

    print("Plan de renombrado:")
    for src, dst in mapping.items():
        print(f"  {src.name}  ->  {dst.name}")

    if not apply:
        print("\nModo dry-run. Usa --apply para ejecutar los renombres.")
        return

    # ejecutar renombres (verificamos de nuevo condiciones para evitar errores)
    for src, dst in mapping.items():
        try:
            if dst.exists() and not dst.samefile(src):
                # esto no debería pasar por la lógica anterior, pero lo comprobamos
                raise FileExistsError(f"Destino ya existe: {dst}")
            src.rename(dst)
            print(f"Renombrado: {src.name} -> {dst.name}")
        except Exception as e:
            print(f"ERROR al renombrar {src} -> {dst}: {e}")

def main():
    parser = argparse.ArgumentParser(description="Renombrar archivos que empiezan por 'WhatsApp' a un conteo desde 4.")
    parser.add_argument('-d', '--dir', type=str, default='.', help='Directorio donde buscar (por defecto: actual).')
    parser.add_argument('--start', type=int, default=4, help='Número inicial (por defecto: 4).')
    parser.add_argument('--apply', action='store_true', help='Aplicar los cambios. Si no se pasa, hace dry-run.')
    args = parser.parse_args()

    directory = Path(args.dir).resolve()
    if not directory.exists() or not directory.is_dir():
        print(f"Directorio no válido: {directory}")
        sys.exit(1)

    files = find_whatsapp_files(directory)
    mapping = safe_rename_mapping(files, start=args.start, directory=directory)
    perform_renames(mapping, apply=args.apply)

if __name__ == '__main__':
    main()
