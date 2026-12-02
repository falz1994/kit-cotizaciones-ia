# Cotizaciones con IA: kit adaptable

Un punto de partida para investigar precios, solicitar cotizaciones y convertir respuestas en datos verificables. El usuario elige el rubro, el tipo de negocio, la ubicación, las fuentes y los canales. Los ejemplos son ficticios y se pueden adaptar a cualquier sector.

## Comenzar en 5 minutos

Necesitas **Python 3.9 o posterior**. No hay que instalar dependencias ni configurar una IA para probar los scripts.

```bash
python3 cotizador.py pendientes --catalogo ejemplos/catalogo.csv --precios ejemplos/precios.csv
python3 cotizador.py solicitud --catalogo ejemplos/catalogo.csv --ids cemento,bloque
python3 cotizador.py validar --catalogo ejemplos/catalogo.csv --precios ejemplos/precios.csv
python3 cotizador.py resumen --catalogo ejemplos/catalogo.csv --precios ejemplos/precios.csv
python3 -m unittest discover -s tests -v
```

El primer comando muestra bloque y pintura: el bloque tiene un precio, pero falta aclarar el impuesto; pintura no tiene observaciones. La solicitud se imprime en pantalla y **no envía mensajes**. Los precios son ilustrativos, no precios de mercado.

## Adáptalo a tu rubro

1. Crea la carpeta `datos-privados/` y copia allí los CSV de `ejemplos/`. Cambia productos, especificaciones, unidades y prioridades. No subas datos privados a GitHub.
2. Define qué tipos de negocios buscas, en qué lugar y por cuáles fuentes autorizas buscar. Consulta las [alternativas de búsqueda](docs/busqueda.md), comprueba precios públicos y registra los proveedores en el CSV.
3. Elige si contactar y por cuál canal. Genera una solicitud corta, revisa el historial y envíala manualmente si lo decides. Solicita únicamente lo que falta.
4. Revisa textos, imágenes, PDF y audios siguiendo la [guía de archivos](docs/archivos.md). Pasa cada observación a `precios.csv`, conservando evidencia y cualquier incertidumbre.
5. Valida y revisa los pendientes. Antes de publicar o importar, confirma equivalencia, unidad, impuestos, moneda, vigencia y fuente. Una fila validada por el programa todavía necesita revisión humana.

Para usar tu IA favorita, copia [el prompt principal](prompts/asistente-cotizaciones.md) y acompáñalo del catálogo, las reglas y los datos que decidas compartir. La IA necesita herramientas de navegación o archivos si le pides usarlos; este repositorio no incluye una integración con un modelo, WhatsApp ni base de datos.

## Qué contiene

| Archivo | Uso |
|---|---|
| [Guía de trabajo](docs/flujo.md) | Investigación, conversación, extracción, control y publicación |
| [Lecciones prácticas](docs/lecciones.md) | Errores frecuentes y controles para evitarlos |
| [Opciones de búsqueda](docs/busqueda.md) | Fuentes para elegir y criterios de verificación |
| [Imágenes, PDF y audios](docs/archivos.md) | Extracción, transcripción y revisión de evidencias |
| [Adaptar a otro rubro](docs/adaptacion.md) | Plantilla de decisiones y ejemplos |
| [Prompts](prompts/asistente-cotizaciones.md) | Instrucciones para una IA y formatos de revisión |
| `cotizador.py` | Pendientes, solicitud, validación y listado local |
| `ejemplos/` | Datos sintéticos y esquema CSV |

## Límites

El programa no convierte unidades, calcula IVA, promedia, verifica evidencia ni comprueba vigencia; tampoco detecta especificaciones incompatibles dentro del mismo ID. `pendientes` considera cubierta una fila válida con impuesto conocido, incluso si es antigua: revisa vigencia y cobertura manualmente. `resumen` lista observaciones sin compararlas. La investigación, contacto, OCR, transcripción y carga en un sistema requieren herramientas y revisión adicionales.

## Compartir en GitHub

El paquete se distribuye bajo la [licencia MIT](LICENSE), que permite usarlo y adaptarlo conservando el aviso de licencia. Si deseas compartir tu propia versión, revisa el contenido y crea tu repositorio. Ejemplo desde una carpeta nueva, después de crear un repositorio remoto:

```bash
git init
git add .
git diff --cached --stat
git diff --cached
git commit -m "Initial quotation toolkit"
git remote add origin URL_DE_TU_REPOSITORIO
git push -u origin HEAD
```

Antes de subir, comprueba que el diff no contenga teléfonos, nombres privados, transcripciones, archivos de sesión, tokens ni cotizaciones confidenciales. `.gitignore` ayuda pero no sustituye la revisión.
