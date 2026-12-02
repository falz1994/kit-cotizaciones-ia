# Adaptación a cualquier rubro

Completa estas decisiones antes de empezar:

| Decisión | Ejemplo construcción | Ejemplo equipos informáticos |
|---|---|---|
| Mercado y fecha | Una ciudad y fecha de consulta | País y fecha de consulta |
| Unidad | Saco de 25 kg | Equipo individual |
| Atributos indispensables | Material, peso, medida | Modelo exacto, RAM, almacenamiento, garantía |
| Condiciones | IVA y transporte | IVA, garantía y disponibilidad |
| Fuentes | Catálogo y cotización | Tienda, distribuidor, cotización |
| Comparabilidad | Igual presentación y resistencia | Igual modelo y configuración |

En alimentos considera peso neto, presentación, conservación y fecha; en servicios, alcance, duración, entregables y condiciones. Una unidad idéntica no basta para concluir que dos variantes son equivalentes.

Edita `catalogo.csv`: un ID por producto y variante comparable. En `precios.csv`, usa punto decimal, fecha `AAAA-MM-DD`, moneda explícita y la unidad exacta del catálogo. El campo `impuesto` acepta `incluido`, `excluido` o `desconocido`. La columna `evidencia` identifica el soporte privado sin incorporarlo al repositorio. `proveedores.csv` es una plantilla manual: el programa no la lee ni contacta a proveedores.

El validador comprueba campos obligatorios, ID, unidad, precio positivo finito, fecha no futura y estado del impuesto. No verifica si la fuente existe o si una especificación coincide. Una fila con impuesto desconocido es válida para conservarla, pero el comando `pendientes` sigue mostrando el producto. Corrige todas las filas indicadas: el programa devuelve código 1 si existen errores y 2 si no puede procesar los archivos.
