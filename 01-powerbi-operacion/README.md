# Dashboard de operación (Power BI)

## Problema
VoltaCR, una red ficticia de carga para autos eléctricos, opera 40 estaciones y 143 cargadores en Costa Rica. Sus datos de ventas, suscripciones y mantenimiento están en tablas separadas, y la gerencia no tiene un solo lugar donde responder:

- **Ventas:** ¿cuánto ingresa, cuánta energía se entrega y cómo cambia de un mes a otro?
- **Rentabilidad:** ¿qué margen queda después de pagar la energía?
- **Uso de la red:** ¿qué estaciones aprovechan bien sus cargadores y cuáles están subutilizadas?
- **Suscripciones:** ¿cuánto ingreso recurrente (MRR) hay y cuántos clientes cancelan?
- **Mantenimiento:** ¿dónde fallan más los cargadores, cuánto tarda la reparación y cuánto cuesta?

## Solución
_Pendiente._

## Resultado
_Pendiente._

## Herramientas
- **Power BI Desktop:** modelo de datos y visualización.
- **Power Query:** carga de las tablas, tipos de datos y parámetro `RutaDatos` con la ubicación de los archivos.
- **DAX:** medidas de ventas, margen, tendencia, utilización, suscripciones y mantenimiento ([ver medidas](medidas_dax_voltacr.txt)).
- **Python (pandas, NumPy):** generación del dataset sintético.

## Cómo reproducirlo
1. **Descarga el repositorio.** Los datos ya vienen en [`data/parquet/`](../data/parquet/); no hace falta generarlos.
2. **Indica dónde están los datos** con el parámetro de Power Query `RutaDatos`. Las 8 tablas lo usan, así que la ruta se cambia en un solo lugar.
   - **Si abres `VoltaCR.pbix`:** ve a *Transformar datos (Transform data) > Editar parámetros (Edit parameters)*, escribe la ruta completa de tu carpeta `data\parquet\` y elige *Aplicar cambios (Apply changes)*. Las tablas, relaciones y medidas ya están creadas, así que no necesitas los pasos 3 a 7.
   - **Si armas el modelo desde cero:** en el Editor de Power Query, crea `RutaDatos` con *Administrar parámetros (Manage Parameters) > Nuevo parámetro (New Parameter)*, de tipo Texto (Text), y sigue con el paso 3.

   La ruta debe ser absoluta y **terminar en barra invertida**, por ejemplo: `C:\proyectos\voltacr-portfolio\data\parquet\`
3. **Carga las 8 tablas:** `sesiones_carga`, `estaciones`, `cargadores`, `cantones`, `calendario`, `usuarios`, `suscripciones` y `tickets_mantenimiento`. El [diccionario de datos](../data/DICCIONARIO_DATOS.md) describe cada una. Crea una consulta en blanco (*Blank Query*) por tabla, con el nombre de la tabla, y cambia solo el nombre del archivo:

   ```powerquery
   let
       Origen = Parquet.Document(File.Contents(RutaDatos & "estaciones.parquet"))
   in
       Origen
   ```

   Después revisa los tipos de datos de cada columna (fechas, enteros y decimales).
4. **Crea las columnas de fecha** en Power Query, porque los campos originales incluyen la hora: `fecha` a partir de `sesiones_carga[inicio]` y `fecha` a partir de `tickets_mantenimiento[fecha_apertura]`. Usa el tipo Fecha (Date), también en `calendario[fecha]`.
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
