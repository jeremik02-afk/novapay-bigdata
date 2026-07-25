# Resultados de Pruebas — Sprint 3 (Integración Python → MongoDB)

## Objetivo

Documentar la ejecución de las pruebas de integración definidas en `docs/test_plan.md` (TC-01, TC-03 y TC-04) que validan que el pipeline Python → MongoDB funciona correctamente de punta a punta, antes de que Power BI consuma los datos en el Sprint 4.

## Entorno de ejecución

| Ítem | Valor |
|---|---|
| Fecha | 2026-07-25 |
| Rama | `feature/integration-tests-python-mongo` (sobre `develop`) |
| Dataset origen | `data/transacciones_novapay.csv` (1,000,000 filas generadas) |
| Dataset limpio | `output/clean_transactions.csv` (939,777 filas tras limpieza) |
| MongoDB | `mongodb-community@7.0` local, `localhost:27017`, base `novapay_db`, colección `transactions` |
| Documentos cargados | 939,777 (vía `mongo/load_batches.py`) |

**Nota sobre las capturas de pantalla:** esta ejecución se hizo en un entorno de terminal sin interfaz gráfica, por lo que no se generaron capturas de pantalla (imágenes) como tal. En su lugar, cada caso incluye la salida real de los comandos ejecutados como evidencia verificable. Si el criterio de aceptación requiere capturas de pantalla literales (por ejemplo, de MongoDB Compass o Power BI), se recomienda tomarlas manualmente al reproducir estos mismos pasos y guardarlas en `docs/screenshots/`.

---

## Caso 1 — Verificación de nulos tras la limpieza (relacionado con TC-01 / TC-02)

**Descripción:** ejecutar `initial_inspection()` sobre `output/clean_transactions.csv` y confirmar que no hay valores nulos en `amount`, `commission` ni `payment_method`.

**Comando ejecutado:**
```python
from cleaning import initial_inspection
df = pd.read_csv("output/clean_transactions.csv")
df = initial_inspection(df)
```

**Resultado (extracto de la salida real):**
```
valores nulos x columna:
transaction_id               0
date                         0
client_id                    0
transaction_type             0
channel                      0
amount                       0
commission                   0
province                     0
status                       0
payment_method               0
quarter                      0
amount_range                 0
commission_percentage        0
is_high_value_transaction    0
dtype: int64

valores duplicados:
0
```

**Verificación del criterio de aceptación:**
```
amount: 0 nulos
commission: 0 nulos
payment_method: 0 nulos

OK: no hay nulos en amount, commission ni payment_method.
Total de filas verificadas: 939777
```

**Estado:** ✅ APROBADO

---

## Caso 2 — Conteo de documentos en MongoDB (TC-03)

**Descripción:** confirmar que `count_documents({})` en MongoDB coincide con el número de filas de `clean_transactions.csv`.

**Comandos ejecutados:**
```bash
wc -l output/clean_transactions.csv
```
```javascript
db.getSiblingDB('novapay_db').transactions.countDocuments({})
```

**Resultado:**
| Fuente | Cantidad |
|---|---|
| Filas en `clean_transactions.csv` (sin encabezado) | 939,777 |
| `count_documents({})` en MongoDB | 939,777 |

**Estado:** ✅ APROBADO — coinciden exactamente.

---

## Caso 3 — Comparación `province_summary()` (Python) vs `aggregate_by_province()` (MongoDB) (TC-04)

**Descripción:** confirmar que el resultado de la agregación por provincia en MongoDB coincide con el resumen equivalente calculado en Python, para las 3 provincias con mayor monto total.

**Resultado (top 3 por `total_amount`):**

| # | Provincia | Transacciones (Python) | Transacciones (Mongo) | Monto total (Python) | Monto total (Mongo) | Coincide |
|---|---|---|---|---|---|---|
| 1 | Panama | 157,176 | 157,176 | 236,574,773.04 | 236,574,773.04 | ✅ |
| 2 | Chiriqui | 157,033 | 157,033 | 235,933,322.53 | 235,933,322.53 | ✅ |
| 3 | Los Santos | 156,721 | 156,721 | 235,576,074.35 | 235,576,074.35 | ✅ |

**Salida real de la verificación:**
```
1. Panama vs Panama: province=True, transactions=(157176 vs 157176) True, amount=(236574773.04 vs 236574773.04) True
2. Chiriqui vs Chiriqui: province=True, transactions=(157033 vs 157033) True, amount=(235933322.53 vs 235933322.53) True
3. Los Santos vs Los Santos: province=True, transactions=(156721 vs 156721) True, amount=(235576074.35 vs 235576074.35) True

OK: las 3 provincias con mayor monto coinciden exactamente entre Python y MongoDB.
```

**Estado:** ✅ APROBADO — coinciden exactamente en provincia, cantidad de transacciones y monto total.

---

## Resumen general

| Caso | Criterio | Resultado |
|---|---|---|
| 1 | Sin nulos en `amount`, `commission`, `payment_method` tras la limpieza | ✅ APROBADO |
| 2 | `count_documents({})` == filas de `clean_transactions.csv` | ✅ APROBADO |
| 3 | `aggregate_by_province()` == `province_summary()` (top 3) | ✅ APROBADO |

No se encontraron inconsistencias entre el CSV limpio y los datos cargados en MongoDB. El pipeline Python → MongoDB queda validado para el Sprint 4.
