# Lecciones prácticas

Estas prácticas ayudan a conservar el contexto y evitar errores durante la búsqueda y el registro de precios. Adáptalas a tu sector y a las herramientas disponibles.

| Hallazgo observado | Práctica reutilizable |
|---|---|
| Parte de la lista estaba disponible en internet. | Buscar fuentes públicas antes de pedir lo que ya está disponible, comprobando fecha y condiciones. |
| La solicitud inicial era demasiado extensa para algunos proveedores. | Enviar un saludo y una lista corta adaptada a su oferta; pedir precio unitario cuando eso sea lo necesario. |
| Algunos borradores se confundieron con mensajes enviados porque el texto del compositor se incluía en la lectura de pantalla. | Verificar el estado en el hilo y conservar constancia; no inferir envío a partir del texto escrito. |
| La interfaz del chat virtualizaba mensajes: leer solo una parte ocultó respuestas recientes; algunos adjuntos tampoco se habían descargado. | Revisar historial completo en ambas direcciones y hacer inventario de PDF, imágenes y audios. Repetir la auditoría de extracción por línea. |
| Un audio inicialmente inaccesible acabó descargado y transcrito, pero solo describía disponibilidad. | No asumir que hay precios en un audio; cotejar transcripción y contenido con el original. |
| Una caja de cable no indicaba longitud, y variantes de calibre o dimensión eran distintas. | No convertir ni combinar hasta confirmar presentación y equivalencia; registrar exclusiones y preguntas pendientes. |
| Los precios llegaban con y sin IVA; otros estaban en unidades distintas. | Preservar original, impuesto y unidad; normalizar solo con factores y condiciones comprobados. |
| Algunas observaciones correspondían a productos ausentes del catálogo. | Diferenciar «sin precio», «precio sin especificación» y «producto aún sin ficha» para no perder información. |
| El sistema calculaba promedios con reglas de confianza y una caché podía mostrar datos anteriores a la carga. | Documentar criterios y verificar la salida real tras importar; investigar discrepancias antes de declarar éxito. |

Los umbrales de confianza, las unidades y las reglas de publicación son decisiones locales, no estándares universales. Bajar arbitrariamente la confianza de un valor para cambiar un promedio no es un método válido: primero hay que investigar su comparabilidad y documentar el criterio. El kit conserva observaciones individuales y no automatiza la importación ni el promedio.

Este paquete implementa una herramienta local portable y documenta el flujo. Para integrar un canal o base de datos, construye y prueba un adaptador específico con tus propias credenciales y permisos.
