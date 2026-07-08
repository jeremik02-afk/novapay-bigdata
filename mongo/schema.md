# Esquema de la Colección `transactions` — MongoDB

Este documento define el modelo de documento esperado para la colección `transactions` en MongoDB. Es el contrato oficial entre los scripts de carga (`mongo_loader.py`) y los scripts de consulta/reportes, de modo que todo el equipo use los mismos nombres de campo y tipos de dato, evitando inconsistencias entre el CSV limpio y los documentos almacenados en Mongo.

## 1. Convenciones aplicadas

- Todos los nombres de campo se escriben en **inglés**, en **snake_case**.
- Los campos booleanos usan el prefijo `is_` (según la convención de nomenclatura del proyecto).
- Los tipos de dato corresponden a los tipos nativos de MongoDB: `String`, `Date`, `Double`, `Boolean`, `Int32`.
- Los 10 campos originales provienen del CSV limpio (originalmente en español en la fuente cruda) y ya traducidos/normalizados al inglés durante la etapa de limpieza.
- Los 4 campos adicionales son derivados, calculados durante el pipeline de enriquecimiento.

## 2. Campos originales (10)

| # | Nombre del campo | Tipo MongoDB | Descripción |
|---|---|---|---|
| 1 | `TRANSACTION_ID` | `String` | Identificador único de la transacción |
| 2 | `TRANSACTION_DATE` | `Date` | Fecha y hora en que se realizó la transacción |
| 3 | `AMOUNT` | `Double` | Monto de la transacción en la moneda indicada |
| 4 | `CURRENCY` | `String` | Código de la moneda (p. ej. `PAB`, `USD`) |
| 5 | `PROVINCE` | `String` | Provincia donde se originó la transacción |
| 6 | `CHANNEL` | `String` | Canal utilizado (p. ej. `app`, `web`, `pos`) |
| 7 | `PAYMENT_METHOD` | `String` | Método de pago (p. ej. `credit_card`, `transfer`) |
| 8 | `CUSTOMER_ID` | `String` | Identificador del cliente que realizó la transacción |
| 9 | `STATUS` | `String` | Estado de la transacción (`completed`, `pending`, `failed`) |
| 10 | `DESCRIPTION` | `String` | Descripción breve o concepto de la transacción |

## 3. Campos derivados (4)

| # | Nombre del campo | Tipo MongoDB | Descripción |
|---|---|---|---|
| 1 | `QUARTER` | `String` | Trimestre calculado a partir de `transaction_date` (p. ej. `Q1`, `Q2`, `Q3`, `Q4`) |
| 2 | `AMOUNT_RANGE` | `String` | Categoría del monto (p. ej. `low`, `medium`, `high`) según reglas de negocio |
| 3 | `COMMISSION_PERCENTAGE` | `Double` | Porcentaje de comisión aplicado sobre `amount` |
| 4 | `IS_HIGH_VALUE_TRANSACTION` | `Boolean` | Indica si la transacción supera el umbral definido como "alto valor" |

## 4. Ejemplo de documento JSON

```json
{
  "transaction_id": "TXN-00019283",
  "transaction_date": "2026-03-14T10:32:00Z",
  "amount": 1450.75,
  "currency": "PAB",
  "province": "Panamá",
  "channel": "app",
  "payment_method": "credit_card",
  "customer_id": "CUST-004521",
  "status": "completed",
  "description": "Pago de servicios",
  "quarter": "Q1",
  "amount_range": "high",
  "commission_percentage": 2.5,
  "is_high_value_transaction": true
}
```

## 5. Checklist de aceptación

| # | Criterio | Cumple |
|---|---|---|
| 1 | `mongo/schema.md` documenta los 14 campos del documento | SI |
| 2 | Cada campo especifica nombre (inglés, snake_case), tipo MongoDB y descripción | SI |
| 3 | El esquema incluye un ejemplo completo de documento JSON con valores representativos | SI |
