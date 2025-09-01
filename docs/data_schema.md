# Esquema de Datos - MiniMed Reports

Este documento describe la estructura y esquema de los datos de los reportes CSV de MiniMed.

## Estructura General

Los reportes de MiniMed contienen datos de monitoreo de insulina y eventos relacionados con el manejo de la diabetes. Los datos se almacenan en formato CSV con múltiples columnas que representan diferentes tipos de eventos y mediciones.

## Columnas Identificadas

### Columnas Principales

| Columna | Tipo | Descripción | Ejemplo |
|---------|------|-------------|---------|
| `Index` | float | Índice secuencial del registro | `17.00000` |
| `Date` | string | Fecha del evento | `2025/08/27` |
| `Time` | string | Hora del evento | `09:01:00` |
| `Event Type` | string | Tipo de evento registrado | `ENTERED_IN_BOLUS_WIZRD` |
| `Value` | float | Valor asociado al evento | `240` |

### Tipos de Eventos Comunes

1. **ENTERED_IN_BOLUS_WIZRD**: Eventos de entrada de bolus de insulina
2. **BG_READING**: Lecturas de glucosa en sangre
3. **BASAL_RATE_CHANGE**: Cambios en la tasa basal
4. **ALARM**: Alarmas del dispositivo
5. **SENSOR_READING**: Lecturas del sensor continuo

## Estructura de Datos

### Formato de Fecha y Hora

- **Fecha**: `YYYY/MM/DD` (ej: `2025/08/27`)
- **Hora**: `HH:MM:SS` (ej: `09:01:00`)
- **Parser**: `%Y/%m/%d %H:%M:%S`

### Valores Numéricos

- Los valores numéricos se almacenan como floats
- Valores nulos se representan como cadenas vacías o `nan`
- Algunos campos pueden contener valores codificados

## Procesamiento de Datos

### Limpieza Inicial

1. **Eliminación de filas vacías**: Se eliminan filas completamente vacías
2. **Eliminación de columnas vacías**: Se eliminan columnas sin datos
3. **Parsing de fechas**: Conversión de strings a datetime
4. **Normalización de valores**: Conversión de tipos de datos

### Validaciones

- Verificación de rangos de fechas válidos
- Validación de tipos de eventos conocidos
- Comprobación de valores numéricos en rangos esperados

## Ejemplo de Datos

```csv
Index,Date,Time,Event Type,Value
17.00000,2025/08/27,09:01:00,,ENTERED_IN_BOLUS_WIZRD,240
18.00000,2025/08/27,09:15:00,,BG_READING,120
19.00000,2025/08/27,09:30:00,,BASAL_RATE_CHANGE,1.2
```

## Mapeo de Columnas

### Columnas de Tiempo
- `Date` + `Time` → `timestamp` (datetime)

### Columnas de Eventos
- `Event Type` → `event_type` (categorical)

### Columnas de Valores
- `Value` → `value` (float)

### Columnas de Metadatos
- `Index` → `record_id` (int)

## Consideraciones Especiales

### Valores Faltantes

- Muchas columnas pueden estar vacías dependiendo del tipo de evento
- Los valores nulos se manejan de forma específica según el contexto

### Codificación

- Los archivos usan codificación UTF-8
- Delimitador: coma (,)
- No hay caracteres de escape especiales

### Tamaño de Datos

- Los archivos pueden ser grandes (2MB+)
- Se recomienda procesamiento en chunks para archivos grandes
- Compresión recomendada para almacenamiento a largo plazo

## Transformaciones Recomendadas

### Para Análisis

1. **Agregación temporal**: Agrupar por día/hora
2. **Filtrado por tipo de evento**: Separar diferentes tipos de eventos
3. **Cálculo de métricas**: Estadísticas por período

### Para Machine Learning

1. **Feature engineering**: Crear características temporales
2. **Normalización**: Escalar valores numéricos
3. **Encoding**: Codificar variables categóricas

## Validación de Calidad

### Checks Automáticos

- [ ] Verificar integridad de fechas
- [ ] Validar tipos de eventos
- [ ] Comprobar rangos de valores
- [ ] Detectar duplicados
- [ ] Verificar secuencia temporal

### Métricas de Calidad

- **Completitud**: Porcentaje de valores no nulos
- **Consistencia**: Coherencia entre tipos de eventos y valores
- **Precisión**: Exactitud de las fechas y valores
- **Actualidad**: Frescura de los datos
