# Esquema de la Colección `transactions` — MongoDB

Este documento define el modelo de documento esperado para la colección `transactions` en MongoDB. Es el contrato oficial entre los scripts de carga (`load_batches.py`) y los scripts de consulta/reportes, de modo que todo el equipo use los mismos nombres de campo y tipos de dato, evitando inconsistencias entre el CSV limpio y los documentos almacenados en Mongo.

## 1. Convenciones aplicadas

- Todos los nombres de campo se escriben en **inglés**, en **snake_case**.
- Los campos booleanos usan el prefijo `is_` (según la convención de nomenclatura del proyecto).
- Los tipos de dato corresponden a los tipos nativos de MongoDB: `String`, `Date`, `Double`, `Boolean`, `Int32`.
- Los 10 campos originales provienen del CSV limpio (originalmente en español en la fuente cruda) y ya traducidos/normalizados al inglés durante la etapa de limpieza.
- Los 4 campos adicionales son derivados, calculados durante el pipeline de transformación.
- La carga a MongoDB se realiza mediante inserciones por lotes de 25,000 documentos.

## 2. Campos originales (10)

| # | Nombre del campo | Tipo MongoDB | Descripción |
|---|---|---|---|
| 1 | `transaction_id` | `Int32` | Identificador único de la transacción |
| 2 | `date` | `Date` | Fecha en que se realizó la transacción |
| 3 | `client_id` | `String` | Identificador del cliente |
| 4 | `transaction_type` | `String` | Tipo de transacción realizada |
| 5 | `channel` | `String` | Canal utilizado (p. ej. `APP`, `WEB`, `AGENTE`, `ATM`) |
| 6 | `amount` | `Double` | Monto de la transacción |
| 7 | `commission` | `Double` | Comisión asociada a la transacción |
| 8 | `province` | `String` | Provincia asociada a la transacción |
| 9 | `status` | `String` | Estado de la transacción (`COMPLETED`, `PENDING`, `REJECTED`) |
| 10 | `payment_method` | `String` | Método utilizado para realizar el pago |

## 3. Campos derivados (4)

| # | Nombre del campo | Tipo MongoDB | Descripción |
|---|---|---|---|
| 1 | `quarter` | `String` | Trimestre y año calculados a partir de la fecha de la transacción, con formato Q1-2025. |
| 2 | `amount_range` | `String` | Categoría del monto (p. ej. `LOW`, `MEDIUM`, `HIGH`) según reglas de negocio |
| 3 | `commission_percentage` | `Double` | Porcentaje de comisión aplicado sobre `amount` |
| 4 | `is_high_value_transaction` | `Boolean` | Indica si la transacción supera el umbral definido como "alto valor" |

## 4. Ejemplo de documento JSON

```json
{
  "transaction_id": 1,
  "date": "2025-02-11T00:00:00.000+00:00",
  "client_id": "CLI39193",
  "transaction_type": "DEPOSITO",
  "channel": "WEB",
  "amount": 1187.5,
  "commission": 7.51,
  "province": "Panama",
  "status": "COMPLETED",
  "payment_method": "BILLETERA_DIGITAL",
  "quarter": "Q1-2025",
  "amount_range": "HIGH",
  "commission_percentage": 0.63,
  "is_high_value_transaction": true
}
```

## 5. Checklist de aceptación

| # | Criterio | Cumple |
|---|---|---|
| 1 | `mongo/schema.md` documenta los 14 campos del documento | SI |
| 2 | Cada campo especifica nombre (inglés, snake_case), tipo MongoDB y descripción | SI |
| 3 | El esquema incluye un ejemplo completo de documento JSON con valores representativos | SI |
| 4 | Los nombres de los campos coinciden con las columnas reales del dataset limpio. | SI |
| 5 | Los tipos de dato documentados corresponden a los datos generados por el pipeline. | SI |
| 6 | El esquema documenta la carga de documentos en lotes de 25,000. | SI |
