# JG360-Tech-Solution — Transactions Data Contract

**Dataset:** `transactions`  
**Version:** `1.0`  
**Status:** Active  
**Domain:** Financial Transactions

## 1. Purpose

This contract defines the expected schema, business domains, validation rules,
and minimum data quality requirements for transaction data processed by
JG360-Tech-Solution.

The contract applies primarily to the Silver layer and all downstream
analytical, reporting, and machine learning workloads.

---

## 2. Schema

| Field | Logical Type | Nullable | Description |
|---|---|---:|---|
| transaction_id | integer | No | Unique transaction identifier |
| date | timestamp | No | Transaction date and time |
| client_id | string | No | Customer identifier |
| transaction_type | string | No | Transaction category |
| channel | string | No | Transaction channel |
| amount | double | No | Transaction amount |
| commission | double | Yes | Transaction commission |
| province | string | No | Province associated with the transaction |
| status | string | No | Transaction status |
| payment_method | string | Yes | Payment method |
| quarter | string | No | Derived quarter in `QN-YYYY` format |
| amount_range | string | No | LOW, MEDIUM or HIGH |
| commission_percentage | double | No | Commission percentage over amount |
| is_high_value_transaction | boolean | No | High-value transaction indicator |

---

## 3. Allowed Domains

### transaction_type

- `DEPOSITO`
- `RETIRO`
- `TRANSFERENCIA`
- `PAGO_SERVICIO`
- `PRESTAMO`

### channel

- `APP`
- `WEB`
- `AGENTE`
- `ATM`

### status

- `COMPLETED`
- `PENDING`
- `REJECTED`

### payment_method

- `TARJETA`
- `EFECTIVO`
- `TRANSFERENCIA_BANCARIA`
- `BILLETERA_DIGITAL`
- `NOT_SPECIFIED`

### amount_range

- `LOW`
- `MEDIUM`
- `HIGH`

---

## 4. Business Rules

### Transaction identifier

`transaction_id` must be:

- non-null;
- positive;
- unique within the dataset.

### Amount

`amount` must be numeric and greater than or equal to zero.

### Commission

`commission`, when present, must be greater than or equal to zero.

### Transaction date

`date` must represent a valid timestamp.

### Amount classification

```text
amount < 50             -> LOW
50 <= amount < 500      -> MEDIUM
amount >= 500           -> HIGH
