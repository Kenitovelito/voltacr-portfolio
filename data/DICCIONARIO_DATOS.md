# VoltaCR · Dataset de portafolio

Red ficticia de carga para autos eléctricos en Costa Rica. Periodo: **1 jun 2025 – 30 nov 2026** (18 meses).
Todos los datos son sintéticos. Las poblaciones, coordenadas y tarifas son aproximadas y solo sirven de referencia.

## Geografía
- **24 estaciones en la GAM**, donde vive la mayor parte de la población y donde la adopción de autos eléctricos es mayor (Escazú, Santa Ana, Belén, Curridabat).
- **4 corredores de carga rápida** en las rutas hacia la costa: Ruta 27 (Orotina), Ruta 1 (San Ramón y Cañas), Ruta 32 (Guápiles).
- **12 destinos turísticos**: playas y hoteles (Jacó, Manuel Antonio, Uvita, Tamarindo, Papagayo, Coco, Sámara, La Fortuna, Puerto Viejo, Puntarenas), más el aeropuerto de Liberia y Limón.
- No hay estaciones en pueblos alejados: la red sigue la demanda (centros comerciales, oficinas, supermercados, rutas y turismo).

## Patrones incluidos
| Patrón | Dónde se ve |
|---|---|
| Horas pico por tipo de estación (oficinas en la mañana, centros comerciales al mediodía y en la tarde, hoteles de noche) | `sesiones_carga.inicio` |
| Fines de semana y viernes/domingo fuertes en corredores y playas | `sesiones_carga` + `calendario` |
| Temporada alta seca (dic–abr), Semana Santa, fin de año, vacaciones de medio año | `calendario` |
| Caída del uso en playas con lluvia fuerte; el Caribe es más seco en set–oct | `clima` |
| Crecimiento de la red (aperturas escalonadas) y de los usuarios | `estaciones.fecha_apertura`, `usuarios` |
| Más fallas en DC y en zonas costeras (humedad y salinidad) | `tickets_mantenimiento` |
| Tarifa eléctrica por franja horaria (punta, valle, nocturna) | `tarifas_energia`, `sesiones_carga.franja_tarifaria` |

## Tablas
| Tabla | Filas | Descripción | Llaves |
|---|---|---|---|
| `cantones` | 36 | Cantón, provincia, zona, lat/lon, población aprox., índice de afluencia | `canton_id`, `canton` |
| `estaciones` | 40 | Nombre, tipo, cantón, zona, lat/lon, fecha de apertura | `estacion_id` |
| `cargadores` | 143 | AC/DC, conector, potencia kW, fabricante | `cargador_id` → `estacion_id` |
| `calendario` | 548 | Feriados, periodos especiales, temporada turística | `fecha` |
| `clima` | 3.836 | Temperatura y lluvia diaria por zona | `fecha` + `zona` |
| `autos` | 12 | Modelos de auto eléctrico con batería y potencia máxima AC/DC | `modelo` |
| `planes` | 3 | Básico, Plus, Pro: mensualidad y descuento por kWh | `plan` |
| `usuarios` | 45.920 | Registro, cantón de residencia, canal de adquisición, auto, sistema operativo | `usuario_id` |
| `suscripciones` | 11.665 | Plan, inicio, fin, estado, mensualidad | `suscripcion_id` → `usuario_id` |
| `sesiones_carga` | 162.138 | Inicio, fin, kWh, precio, monto, plan, método de pago, primera carga, franja, costo de energía | `sesion_id` → `cargador_id`, `usuario_id` |
| `tickets_mantenimiento` | 915 | Falla, código, apertura, cierre, horas fuera de servicio, costo | `ticket_id` → `cargador_id` |
| `tarifas_energia` | 3 | Costo de la energía para VoltaCR por franja | `franja` |
| `campanas_marketing` | 2.618 | Datos diarios **tal como los reportan** Meta, Google Ads y TikTok (en UTC) | `fecha` + `campana` |
| `telemetria_iot` | 1.249.248 | Estado, potencia y temperatura de cada cargador cada 15 min (1 set – 30 nov 2026) | `timestamp` + `cargador_id` |
| `eventos_app` | 372.144 | Instalación, registro, búsqueda, ver estación, reserva, inicio de carga, pago (1 jun – 30 nov 2026) | `evento_id` → `usuario_id` |
| `kpi_diario_canton` | 11.508 | Registros, primeras cargas, sesiones e ingresos diarios por cantón de la GAM | `fecha` + `canton` |
| `campana_geo` | 21 | Diseño del geo test: grupo prueba/control, fechas, inversión | `canton` |

Unidades: montos en colones (₡, `_crc`), inversión publicitaria en USD (`_usd`), energía en kWh, potencia en kW.
Precio al público ficticio: ₡185/kWh en AC y ₡265/kWh en DC, con el descuento del plan aplicado.

## Formatos
- `csv/`: para Excel, Power BI y Tableau (UTF-8, separado por comas).
- `parquet/`: para Python, Athena/Glue, DuckDB y Spark (18 MB contra 112 MB en CSV).

## Cómo se usa en el portafolio
| Pieza | Tablas principales |
|---|---|
| 1. Dashboard de operación en Power BI | `sesiones_carga`, `estaciones`, `cargadores`, `suscripciones`, `calendario` |
| 2. Antes / después de Excel | `sesiones_carga` exportado por estación y mes, consolidado con Power Query |
| 3. Dashboard de campañas | `campanas_marketing`, `usuarios`, `eventos_app` |
| 4. Informe de QA de datos | `campanas_marketing` vs. `usuarios.canal_adquisicion` |
| 5. Pipeline automatizado | `telemetria_iot` → S3 → Glue → Athena → alertas |
| 6. Geo test de incrementalidad | `kpi_diario_canton` + `campana_geo` (GeoLift en R) |

## Reproducir
```
pip install pandas numpy pyarrow
python generar_voltacr.py
```
Semilla fija (42): siempre genera los mismos datos.
