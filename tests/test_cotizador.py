import csv
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / 'cotizador.py'
CAT = ROOT / 'ejemplos/catalogo.csv'
PRE = ROOT / 'ejemplos/precios.csv'


def run(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)], text=True, capture_output=True)


class FlujoTest(unittest.TestCase):
    def test_pendientes_y_solicitud(self):
        result = run('pendientes', '--catalogo', CAT, '--precios', PRE)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('bloque |', result.stdout)
        self.assertIn('pintura |', result.stdout)
        self.assertNotIn('cemento |', result.stdout)
        result = run('solicitud', '--catalogo', CAT, '--ids', 'cemento,bloque')
        self.assertEqual(result.returncode, 0)
        self.assertIn('Saco de 25 kg', result.stdout)
        self.assertEqual(run('solicitud', '--catalogo', CAT, '--ids', 'inexistente').returncode, 2)

    def test_rechaza_unidades_y_precio_invalidos(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'precios.csv'
            with PRE.open(encoding='utf-8', newline='') as f:
                rows = list(csv.DictReader(f))
            rows[0]['unidad'] = 'caja'
            rows[1]['precio'] = 'NaN'
            with path.open('w', encoding='utf-8', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=rows[0].keys())
                writer.writeheader()
                writer.writerows(rows)
            result = run('validar', '--catalogo', CAT, '--precios', path)
            self.assertEqual(result.returncode, 1)
            self.assertIn('unidad distinta', result.stderr)
            self.assertIn('precio inválido', result.stderr)

    def test_resumen_conserva_fuentes_sin_promediar(self):
        result = run('resumen', '--catalogo', CAT, '--precios', PRE)
        self.assertEqual(result.returncode, 0)
        self.assertIn('Proveedor Ejemplo', result.stdout)
        self.assertIn('desconocido', result.stdout)
        self.assertNotIn('promedio', result.stdout)


if __name__ == '__main__':
    unittest.main()
