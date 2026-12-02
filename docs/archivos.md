# Imágenes, PDF y audios

El programa incluido **no descarga adjuntos, no hace OCR ni transcribe audio**. Para trabajar con ellos, utiliza herramientas disponibles en tu entorno o hazlo manualmente. El usuario decide qué archivos compartir y si permite servicios externos. No subas archivos, transcripciones ni datos de contacto a un repositorio público sin comprobar que tienes derecho a hacerlo y sin eliminar información privada.

## Preparación y registro

1. Guarda los originales en `datos-privados/` y mantén un índice privado que relacione cada archivo con proveedor, fecha de recepción y conversación. Evita nombres de archivo con datos personales innecesarios.
2. Revisa el hilo y sus adjuntos completos: un chat puede cargar solo una parte del historial. Anota archivo, tipo, páginas o duración y estado: pendiente, procesado, revisado o ilegible.
3. Descarga por las funciones normales del canal cuando tengas acceso y autorización. Comprueba que el archivo abre y tiene contenido; un enlace o una vista previa no confirma que el archivo se haya descargado correctamente.
4. Tras extraer, compara cada cifra y medida con la página, imagen o marca de tiempo original. La IA puede confundir decimales, unidades, impuestos o negaciones. Si no se entiende, registra la duda y solicita aclaración.

## Imágenes y documentos

- **Imagen legible:** abre y examina la imagen completa. Para una proforma o factura fotografiada, verifica cada línea, unidad, subtotal y nota de IVA.
- **PDF con texto seleccionable:** una opción local es `pdftotext -layout datos-privados/documento.pdf datos-privados/documento.txt` si Poppler está instalado. Revisa también visualmente todas las páginas, porque el texto puede perder tablas o notas.
- **Imagen o PDF escaneado:** aplica OCR local, por ejemplo Tesseract para imágenes, o una herramienta de OCR que soporte PDF. Selecciona el idioma disponible. Para PDF escaneados, renderiza sus páginas a imágenes antes del OCR si tu herramienta lo requiere. Revisa que ninguna página o columna quede fuera y coteja el resultado con el original.
- Si usas OCR en la nube, comprueba previamente permisos, costos, límites y tratamiento de los datos; no incluyas credenciales en los archivos del repositorio.

## Audio

1. Descarga el audio autorizado y verifica que se reproduce y contiene voz. Guarda el original privado.
2. Si tu transcriptor requiere un formato distinto y tienes FFmpeg instalado, puedes crear una copia compatible: `ffmpeg -i datos-privados/audio.ogg -ac 1 -ar 16000 datos-privados/audio.wav`. No reemplaces el original.
3. Usa una herramienta de transcripción local o un servicio externo que el usuario haya elegido. Configura el idioma y, si es necesario, divide audios largos en fragmentos con marcas de tiempo; los requisitos y formatos dependen del servicio. Los servicios externos pueden tener costos y recibir el contenido.
4. Escucha las partes relevantes y contrasta especialmente cifras, medidas, moneda, impuestos, disponibilidad y palabras como «no». Una lista de productos disponibles sin cifra no constituye un precio.

## De la evidencia al CSV

Crea una fila por observación verificable. El campo `evidencia` puede contener un identificador interno y página o marca de tiempo, por ejemplo `doc-001 p.2` o `audio-001 00:35`; guarda el índice de correspondencias en privado. Conserva la transcripción como apoyo, no como prueba infalible. Registra lo que falta y no completes valores por suposición.
