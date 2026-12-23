# TermuxCommander — termuxDC

Repositorio oficial del proyecto: **termuxc**.

> **Tu dispositivo. Tu infraestructura. Tu decisión.**

**BlackMamba Engineering · Prototipo v0.1.0-dev**

TermuxCommander es un orquestador local-first de capacidades de ingeniería para Android. No es un clon de Desktop Commander ni un gestor remoto de acceso universal. Su responsabilidad es traducir intenciones a operaciones tipadas, evaluar el alcance autorizado y delegar a adaptadores independientes.

## Arquitectura

```mermaid
flowchart TD
  U[Operador / agente autorizado] --> C[Catálogo de capacidades]
  C --> P[Motor de políticas]
  P --> R[Planificador y despacho]
  R --> L[Inventario local]
  R -. futuro .-> USB[USB-C Bridge: SAF]
  R -. futuro .-> G[Git adapter]
  R -. futuro .-> A[Termux API adapter]
  L --> O[Resultado agregado]
  USB -. futuro .-> O
  O --> U
```

## Qué existe hoy

| Capacidad | Estado |
|---|---|
| Diagnóstico local y catálogo | Implementado |
| Planificar una capacidad sin ejecutarla | Implementado |
| Inventario de metadatos de directorio seleccionado | Implementado |
| Límites de entradas y profundidad; exclusión de enlaces | Implementado |
| Salida JSON agregada sin nombres ni contenido | Implementado |
| Adaptador USB-C Bridge/SAF | Diseñado, no conectado |
| Git, procesos, Termux:API | Planificado |
| Gateway MCP y aprobación por dispositivo | Planificado |
| Prueba física Android/USB | Pendiente |

El núcleo no abre puertos, ejecuta comandos arbitrarios, accede a otras aplicaciones, escribe archivos, ni obtiene credenciales. No afirma que las rutas USB sean accesibles a Termux.

## Prueba local

Requiere Python 3.11+; el inventario usa descriptores de directorio POSIX compatibles con Linux. En Termux, instala Python desde sus repositorios habituales. No requiere root ni paquetes de pip.

```bash
git clone https://github.com/iyarigomez88-byte/termuxc.git
cd termuxc
python -m commander doctor
python -m commander plan usb.inventory
mkdir -p demo
printf 'Prueba local\n' > demo/example.txt
python -m commander inventory --root ./demo --max-entries 1000 --max-depth 5
python -m unittest discover -s tests -v
```

El directorio debe ser seleccionado por el operador. El ejemplo usa datos sintéticos. El inventario devuelve conteos, no rutas ni contenidos. Si el resultado es parcial, no permite inferir que un archivo no exista.

## Identidad e interoperabilidad

- **USB-C Bridge** ([repositorio independiente](https://github.com/iyarigomez88-byte/Usb)) conserva la responsabilidad de seleccionar orígenes mediante Android SAF, inventariar metadatos y revisar candidatos localmente.
- Commander será el plano de control: catálogo, políticas, logística de ejecución, contratos y resultados agregados. No duplicará el scan engine de USB-C Bridge.
- Atenea, periféricos y otros proyectos podrán registrar adaptadores independientes cuando existan contratos y autorizaciones explícitas.
- Los upstream externos se estudian como referencia; no se ha copiado su código en este prototipo.

Consulta [ROADMAP.md](ROADMAP.md), [arquitectura y contratos](docs/architecture.md), [seguridad](SECURITY.md) y [referencias](docs/references.md).

**Licencia de distribución:** pendiente de decisión del autor; la publicación de código no implica otorgar una licencia de reutilización.
