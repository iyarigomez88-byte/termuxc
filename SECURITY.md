# Seguridad

## Alcance de esta versión

- CLI local; sin servidor HTTP/MCP, sockets ni ejecución de shell.
- Solo metadatos, raíces seleccionadas de forma explícita, sin leer contenido.
- No seguir enlaces simbólicos en el árbol; presupuestos de profundidad y entradas.
- Errores CLI sin rutas ni mensajes del sistema.
- Sin root, sin búsqueda de secretos, sin recuperación automática de cuentas.
- No usar datos sensibles en fixtures, pruebas, Git, reportes o futuras telemetrías.

## Limitaciones y controles futuros

El núcleo no es una sandbox completa. Confía en el directorio inicial elegido por el operador y en el sistema operativo; el acceso Android depende del proveedor y los permisos concedidos. No garantiza protección frente a modificaciones concurrentes privilegiadas, volúmenes virtuales hostiles ni detección plena de montajes del mismo dispositivo.

Un gateway futuro deberá usar autenticación, autorización por capacidad, caducidad y revocación de sesiones, redes privadas o canal autenticado, consentimiento verificable, límites de payload y salida, y registro mínimo. No habilitar endpoint público de comandos. La integración USB no expondrá códigos de recuperación ni datos de archivos individuales al agente.

Reportar vulnerabilidades por un canal privado acordado con el propietario antes de divulgar detalles.
