# Roadmap y logística de ingeniería

Un hito se considera terminado únicamente cuando cumple sus pruebas de aceptación.

| Fase | Entrega | Criterio de salida |
|---|---|---|
| 0 | Núcleo local original | Pruebas sintéticas de catálogo, presupuestos, exclusión de enlaces y salida agregada |
| 1 | Validación Termux | Doctor e inventario sintético en Android real; reportar versión, reinicios, errores y tiempos |
| 2 | Adaptador USB-C Bridge | Contrato versionado, consentimiento SAF, reconexión, cancelación, respuesta agregada |
| 3 | Orquestador durable | Jobs con ID opaco, máquina de estados, checkpoints, auditoría sin valores sensibles |
| 4 | Adaptadores Git y Termux:API | Lectura primero, operaciones tipadas y pruebas por capacidad |
| 5 | Gateway MCP opcional | Autenticación, alcance por sesión, revocación, aprobación humana, pruebas de abuso |
| 6 | Aplicación Android | Consentimiento visible, cola, cancelación, estado y exportación controlada |
| 7 | SDK de adaptadores | Compatibilidad por versión, permisos declarados, aislamiento y proceso de revisión |

## Carriles paralelos (sin saltar puertas de seguridad)

- Compatibilidad: Android/Termux, FAT32/exFAT y almacenamiento SAF, sin suponer rutas de montaje.
- Confiabilidad: fixture pequeña, benchmark de 10k entradas y pruebas de desconexión en medio físico de prueba.
- Seguridad: amenazas por agente, datos no confiables, exposición accidental de metadatos y privilegios mínimos.
- Entrega: CI en Linux, pruebas reproduci­bles, notas de versión y posterior validación en Android real.

## Métricas pendientes de medir

Latencia del catálogo; entradas por segundo y memoria pico; fallos por origen; tiempo de cancelación; recuperación de checkpoints; resultados bloqueados por política. No declarar métricas ficticias ni equivalencia con herramientas maduras.
