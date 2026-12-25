# Dashboard de operación (Power BI)

## Problema
VoltaCR, una red ficticia de carga para autos eléctricos, opera 40 estaciones y 143 cargadores en Costa Rica. Sus datos de ventas, suscripciones y mantenimiento están en tablas separadas, y la gerencia no tiene un solo lugar donde responder:

- **Ventas:** ¿cuánto ingresa, cuánta energía se entrega y cómo cambia de un mes a otro?
- **Rentabilidad:** ¿qué margen queda después de pagar la energía?
- **Uso de la red:** ¿qué estaciones aprovechan bien sus cargadores y cuáles están subutilizadas?
- **Suscripciones:** ¿cuánto ingreso recurrente (MRR) hay y cuántos clientes cancelan?
- **Mantenimiento:** ¿dónde fallan más los cargadores, cuánto tarda la reparación y cuánto cuesta?

## Solución
Un reporte de Power BI con cuatro páginas, sobre un modelo de 8 tablas relacionadas y 28 medidas DAX. La primera es una guía de lectura; en las otras tres, los filtros de año, mes y zona se mantienen al cambiar de página.

**1. Guía:** los cinco hallazgos principales y un glosario con el significado de cada indicador.

![Página Guía: cinco hallazgos con su acción sugerida y glosario de términos](capturas/0-guia.png)

**2. Resumen ejecutivo:** cuánto se vende, qué margen queda y cómo evolucionan los ingresos y los usuarios.

![Página Resumen ejecutivo: indicadores principales, ingresos por mes, por plan y por tipo de estación](capturas/1-resumen-ejecutivo.png)

**3. Red de estaciones:** dónde se generan los ingresos y cuánto se aprovecha cada estación.

![Página Red de estaciones: mapa de ingresos, utilización, kWh por cargador y detalle por estación](capturas/2-red-de-estaciones.png)

**4. Operación:** a qué horas se carga, cuánto cuesta la energía y dónde se tarda más en reparar.

![Página Operación: sesiones por hora y día, costo por franja, fallas y MTTR por zona, e ingresos por temporada](capturas/3-operacion.png)

## Resultado
Entre junio de 2025 y noviembre de 2026, la red vendió ₡762.8 millones en 162,138 sesiones, con un margen de 57.2 % después de pagar la energía. El reporte deja ver cinco hallazgos:

1. **La hora punta encarece la operación.** Reúne el 36 % de las sesiones, pero el 49 % del costo de energía: cada kWh cuesta ₡128 en punta, ₡78 en valle y ₡46 en la noche. *Acción sugerida:* probar un incentivo para mover cargas a valle o a la noche.
2. **Más fallas no significa peor servicio.** La GAM registra más fallas (406 de 915) porque tiene más cargadores, y es donde menos dura cada una: 26 horas en promedio. En el Caribe hay solo 77, pero cada una deja el equipo 65 horas fuera de servicio. *Acción sugerida:* revisar repuestos y técnicos fuera de la GAM.
3. **La temporada alta seca es la mejor por día.** Ingresan ₡1.60 millones diarios, frente a ₡1.32 millones en la verde lluviosa y ₡1.26 millones en la media. Se compara por día porque las temporadas no duran lo mismo. La red también creció durante el periodo, así que la diferencia no se debe solo a la temporada. *Acción sugerida:* tener los cargadores revisados antes de diciembre.
4. **El sábado es el día de mayor demanda.** Suma 27,762 sesiones, el 17 % del total. En un sábado promedio hay 356 cargas; en un martes, el día más bajo, 259. *Acción sugerida:* evitar los mantenimientos programados en fin de semana.
5. **La utilización por horas castiga a los corredores.** Marcan 7.8 % frente al 17.9 % de la red, porque 12 de sus 16 cargadores son rápidos (DC) y terminan cada carga en menos tiempo. Medidos en energía, rinden más: 30,381 kWh por cargador, frente a un promedio de 24,673. Por eso el reporte muestra ambos indicadores juntos. *Acción sugerida:* evaluarlos también por kWh por cargador.

Los datos son sintéticos: los hallazgos muestran el tipo de análisis, no el comportamiento de un mercado real.

## Herramientas
- **Power BI Desktop:** modelo de datos y visualización.
- **Power Query:** carga de las tablas, tipos de datos y parámetro `RutaDatos` con la ubicación de los archivos.
- **DAX:** medidas de ventas, margen, tendencia, utilización, suscripciones y mantenimiento ([ver medidas](medidas_dax_voltacr.txt)).
- **Python (pandas, NumPy):** generación del dataset sintético.

## Cómo reproducirlo
Necesitas Power BI Desktop en Windows. Hay dos versiones del mismo reporte:

| Archivo | Para qué sirve | ¿Trae los datos? |
|---|---|---|
| `VoltaCR.pbix` | Ver y explorar el reporte | Sí, se abre listo para usar |
| `VoltaCR.pbip` | Revisar o modificar el modelo y las páginas como archivos de texto | No, hay que cargarlos |

### Cargar los datos después de clonar
Hace falta si abres el `.pbip` o si quieres actualizar el `.pbix`.

1. **Clona o descarga el repositorio completo.** Los datos ya vienen en [`data/parquet/`](../data/parquet/); no hace falta generarlos.
2. **Abre `VoltaCR.pbip`.** La página Guía ya se ve completa, pero los gráficos de las demás aparecen vacíos hasta que cargues los datos.
3. **Cambia la ruta:** en *Transformar datos (Transform data) > Editar parámetros (Edit parameters)*, escribe en `RutaDatos` la ruta completa de tu carpeta `data\parquet\`. Debe **terminar en barra invertida**, por ejemplo: `C:\proyectos\voltacr-portfolio\data\parquet\`
4. **Carga las tablas** con *Aplicar cambios (Apply changes)* y, si los gráficos siguen vacíos, con *Actualizar (Refresh)*. Para comprobarlo, la página Resumen ejecutivo debe mostrar 162,138 sesiones.
5. **Si el mapa no aparece,** actívalo en *Archivo > Opciones y configuración > Opciones > Seguridad (File > Options and settings > Options > Security)*. Necesita conexión a internet.

### Armar el modelo desde cero
Solo si quieres repetir la construcción paso a paso.

1. **Crea el parámetro `RutaDatos`** en el Editor de Power Query, con *Administrar parámetros (Manage Parameters) > Nuevo parámetro (New Parameter)*, de tipo Texto (Text) y con la ruta de tu carpeta `data\parquet\`. Las 8 tablas lo usan, así que la ruta se cambia en un solo lugar.
2. **Carga las 8 tablas:** `sesiones_carga`, `estaciones`, `cargadores`, `cantones`, `calendario`, `usuarios`, `suscripciones` y `tickets_mantenimiento`. El [diccionario de datos](../data/DICCIONARIO_DATOS.md) describe cada una. Crea una consulta en blanco (*Blank Query*) por tabla, con el nombre de la tabla, y cambia solo el nombre del archivo:

   ```powerquery
   let
       Origen = Parquet.Document(File.Contents(RutaDatos & "estaciones.parquet"))
   in
       Origen
   ```

   Después revisa los tipos de datos de cada columna (fechas, enteros y decimales).
3. **Crea las columnas de fecha** en Power Query, porque los campos originales incluyen la hora: `fecha` a partir de `sesiones_carga[inicio]` y `fecha` a partir de `tickets_mantenimiento[fecha_apertura]`. Usa el tipo Fecha (Date), también en `calendario[fecha]`.
4. **Crea las columnas de apoyo para los gráficos:**

   | Columna | Dónde se crea | Contenido |
   |---|---|---|
   | `estaciones[tipo_nombre]` | Power Query | Tipo de estación legible, por ejemplo "Centro comercial" |
   | `estaciones[nombre_corto]` | Power Query | Nombre sin el prefijo "VoltaCR" |
   | `calendario[temporada_nombre]` | Power Query | Temporada turística legible |
   | `calendario[mes_nombre]` | Power Query | Mes abreviado, ordenado por `mes` |
   | `sesiones_carga[franja_nombre]` | Power Query | Franja tarifaria legible |
   | `calendario[dia_nombre]` | DAX | Día abreviado, ordenado por `dia_semana` |
   | `sesiones_carga[Hora]` | DAX | `HOUR ( sesiones_carga[inicio] )` |

   El orden se define con *Ordenar por columna (Sort by column)*. Las fórmulas están en la [carpeta de tablas del modelo](VoltaCR.SemanticModel/definition/tables/).
5. **Relaciona las tablas** con estas 8 relaciones (uno a varios, filtro en una sola dirección):

   | Desde (1) | Hacia (varios) | Columna |
   |---|---|---|
   | `cantones` | `estaciones` | `canton` |
   | `estaciones` | `cargadores` | `estacion_id` |
   | `cargadores` | `sesiones_carga` | `cargador_id` |
   | `cargadores` | `tickets_mantenimiento` | `cargador_id` |
   | `calendario` | `sesiones_carga` | `fecha` |
   | `calendario` | `tickets_mantenimiento` | `fecha` |
   | `usuarios` | `sesiones_carga` | `usuario_id` |
   | `usuarios` | `suscripciones` | `usuario_id` |

   `suscripciones` queda sin relación con `calendario`: sus medidas filtran las fechas directamente en DAX.
6. **Marca `calendario` como tabla de fechas** (*Mark as date table*) con la columna `fecha`. Las medidas de tendencia lo necesitan.
7. **Crea las medidas:** agrega una tabla vacía llamada `_Medidas` y copia en ella cada medida de [`medidas_dax_voltacr.txt`](medidas_dax_voltacr.txt). El formato sugerido está en los comentarios.
