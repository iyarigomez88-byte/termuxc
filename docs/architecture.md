# Arquitectura y contratos

## ADR-001: Control plane independiente del data plane

Commander planifica y autoriza operaciones; USB-C Bridge es propietario del acceso a SAF y su índice. Un adaptador futuro negociará capacidades con una versión de contrato, sin convertir content URIs en rutas físicas.

## ADR-002: Capacidades tipadas, no una consola remota

El catálogo es una lista explícita. Una solicitud desconocida se rechaza. Las operaciones implementadas son lectura local. Los adaptadores previstos no se ejecutan hasta registrarse, pasar pruebas y obtener autorización. No se concede acceso remoto a shell.

## ADR-003: Separación de operador y agente

Solo el operador selecciona el directorio o árbol SAF. Un futuro agente recibirá un identificador opaco y un alcance revocable; no enviará rutas arbitrarias. El resultado no contiene nombres, rutas, credenciales o bytes personales.

## Contrato conceptual v1 (no gateway implementado)

Solicitud interna: request_id, capability, scope_id, budget, mode (plan/execute).
Respuesta: request_id, status, adapter_version, counters, partial, reason_code.
Estados propuestos: queued, awaiting_approval, running, partial, succeeded, failed, cancelled.

En USB-C Bridge, scope_id representa una autorización local del árbol. El adaptador devuelve estadísticas y estatus. La revisión de un archivo individual permanece en una UI local de USB-C Bridge. Ningún proceso necesita credenciales para probar el inventario.

## Operación y fallos

El inventario actual conserva descriptores abiertos durante cada rama y limita la profundidad a 32. No sigue symlinks ni cruza dispositivos detectados por st_dev. Identidad inode/device y comparación al abrir mitigan intercambios de entradas. No es un aislamiento general contra un sistema de archivos malicioso, montajes concurrentes o un proceso privilegiado.
