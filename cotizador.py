#!/usr/bin/env python3
"""Preparar solicitudes y validar observaciones locales de precios. Solo biblioteca estándar."""
import argparse
import csv
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path
import sys

CATALOGO = ('id', 'producto', 'especificacion', 'unidad', 'prioridad')
PRECIOS = ('producto_id', 'proveedor', 'precio', 'moneda', 'unidad', 'fecha', 'fuente', 'impuesto', 'evidencia')


def leer(ruta, campos):
    with open(ruta, encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        faltan = set(campos) - set(reader.fieldnames or ())
        if faltan:
            raise ValueError(f'{ruta}: faltan columnas: {", ".join(sorted(faltan))}')
        return [{k: (v or '').strip() for k, v in row.items() if k is not None} for row in reader]


def catalogo(ruta):
    productos = leer(ruta, CATALOGO)
    ids = set()
    for p in productos:
        if any(not p[k] for k in CATALOGO):
            raise ValueError('Cada producto necesita id, nombre, especificación, unidad y prioridad.')
        if p['id'] in ids:
            raise ValueError(f"ID duplicado: {p['id']}")
        ids.add(p['id'])
    return productos


def revisar(productos, ruta):
    indice = {p['id']: p for p in productos}
    buenos, errores = [], []
    for n, row in enumerate(leer(ruta, PRECIOS), 2):
        motivos = []
        if any(not row[k] for k in PRECIOS): motivos.append('faltan campos')
        producto = indice.get(row['producto_id'])
        if not producto: motivos.append('producto desconocido')
        elif row['unidad'].casefold() != producto['unidad'].casefold(): motivos.append('unidad distinta del catálogo; requiere revisión')
        try:
            valor = Decimal(row['precio'])
            if not valor.is_finite() or valor <= 0: raise InvalidOperation
        except InvalidOperation:
            motivos.append('precio inválido')
        try:
            fecha = date.fromisoformat(row['fecha'])
            if fecha > date.today(): motivos.append('fecha futura')
        except ValueError: motivos.append('fecha inválida; use AAAA-MM-DD')
        if row['impuesto'] not in ('incluido', 'excluido', 'desconocido'): motivos.append('impuesto debe ser incluido, excluido o desconocido')
        if motivos: errores.append((n, motivos))
        else: buenos.append(row)
    return buenos, errores


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='comando', required=True)
    for nombre in ('pendientes', 'validar', 'resumen'):
        p = sub.add_parser(nombre)
        p.add_argument('--catalogo', required=True)
        p.add_argument('--precios', required=True)
    p = sub.add_parser('solicitud')
    p.add_argument('--catalogo', required=True)
    p.add_argument('--ids', required=True, help='IDs separados por coma')
    args = parser.parse_args()
    try:
        productos = catalogo(args.catalogo)
        if args.comando == 'solicitud':
            indice = {p['id']: p for p in productos}
            ids = [s.strip() for s in args.ids.split(',') if s.strip()]
            if not ids or any(i not in indice for i in ids): raise ValueError('Indique IDs existentes, separados por coma.')
            print('Buen día. ¿Podría ayudarme con el precio unitario de estos productos?\n')
            for i in ids:
                p = indice[i]
                print(f"- {p['producto']}: {p['especificacion']} ({p['unidad']})")
            print('\nSi puede, indique moneda, disponibilidad y si el precio incluye impuestos. Muchas gracias.')
            return 0
        buenos, errores = revisar(productos, args.precios)
        for n, motivos in errores: print(f'Fila {n}: {"; ".join(motivos)}', file=sys.stderr)
        if args.comando == 'validar':
            print(f'{len(buenos)} observaciones válidas; {len(errores)} filas con errores.')
        elif args.comando == 'pendientes':
            # Solo cuentan registros con impuestos aclarados; una observación no garantiza vigencia.
            cubiertos = {p['producto_id'] for p in buenos if p['impuesto'] != 'desconocido'}
            for p in productos:
                if p['id'] not in cubiertos: print(f"{p['id']} | {p['producto']} | {p['especificacion']} | {p['unidad']}")
        else:
            for p in productos:
                filas = [r for r in buenos if r['producto_id'] == p['id']]
                print(f"{p['id']} | {p['producto']} | {len(filas)} observaciones")
                for r in filas: print(f"  {r['precio']} {r['moneda']}/{r['unidad']} | {r['proveedor']} | {r['fecha']} | IVA {r['impuesto']} | {r['fuente']}")
        return 1 if errores else 0
    except (OSError, ValueError, csv.Error) as e:
        print(f'Error: {e}', file=sys.stderr)
        return 2

if __name__ == '__main__':
    sys.exit(main())
