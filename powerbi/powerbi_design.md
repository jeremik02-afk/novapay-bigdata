# Diseño de Power BI

## Objetivo

Este documento define el diseño del modelo de datos y del dashboard ejecutivo para el proyecto **NovaPay Panamá S.A.** antes de comenzar su implementación en Power BI.

---

# Tabla principal

La tabla principal del modelo de datos será **Transactions**, la cual provendrá del archivo **clean_transactions.csv** generado durante el pipeline de limpieza y transformación en Python.

---

# Modelo de datos

La tabla **Transactions** estará compuesta por las siguientes columnas y sus respectivos tipos de datos en Power BI.


| Columna                     | Descripción                                                                                  | Tipo de dato en Power BI |
| --------------------------- | -------------------------------------------------------------------------------------------- | ------------------------ |
| `transaction_id`            | Identificador único de la transacción                                                       | Whole Number             |
| `date`                      | Fecha de la transacción convertida al formato Date                                          | Date                     |
| `client_id`                 | Código identificador del cliente                                                            | Text                     |
| `transaction_type`          | Tipo de operación realizada (DEPOSITO, RETIRO, TRANSFERENCIA, PAGO_SERVICIO, PRESTAMO)       | Text                     |
| `channel`                   | Canal utilizado para la transacción (APP, WEB, AGENTE, ATM)                                  | Text                     |
| `amount`                    | Monto de la transacción limpio y convertido a valor numérico                                | Decimal Number           |
| `commission`                | Comisión asociada a la transacción, con valores nulos tratados                              | Decimal Number           |
| `province`                  | Provincia de Panamá asociada a la transacción                                                | Text                     |
| `status`                    | Estado de la transacción (COMPLETED, PENDING, REJECTED)                                     | Text                     |
| `payment_method`            | Método utilizado para realizar la transacción, con valores nulos reemplazados                | Text                     |
| `quarter`                   | Trimestre y año de la transacción generado a partir de la fecha (ejemplo: Q1-2025)            | Text                     |
| `amount_range`              | Clasificación del monto según su valor (LOW, MEDIUM, HIGH)                                  | Text                     |
| `commission_percentage`     | Porcentaje calculado de comisión respecto al monto de la transacción, redondeado a 2 decimales | Decimal Number           |
| `is_high_value_transaction` | Indica si el monto es mayor o igual a 500 y el estado de la transacción es COMPLETED         | True/False               |

---

# Columnas utilizadas en el dashboard

El dashboard utilizará las siguientes columnas:

| Columna               | Uso                                                                                                       |
| --------------------- | --------------------------------------------------------------------------------------------------------- |
| `date`                | Mostrar la evolución temporal de los montos mediante el gráfico de líneas.                                |
| `province`            | Representar el monto total por provincia y servir como segmentador (slicer).                              |
| `channel`             | Mostrar la distribución de transacciones por canal y servir como segmentador (slicer).                    |
| `transaction_type`    | Mostrar el resumen por tipo de transacción en la matriz.                                                  |
| `status`              | Mostrar el estado de las transacciones en la matriz y calcular el porcentaje de transacciones rechazadas. |
| `amount`              | Calcular el monto total y alimentar las visualizaciones relacionadas con montos.                          |
| `commission`          | Calcular la comisión promedio mediante una medida DAX.                                                    |

---

# Medidas DAX

Se crearán las siguientes tres medidas para el dashboard.

### Medida 1: Total Amount

Calcula el monto total de todas las transacciones.

```DAX
Total Amount =
    SUM(Transactions[amount])
```

### Medida 2: Average Commission

Calcula la comisión promedio cobrada por transacción.

```DAX
Average Commission =
    AVERAGE(Transactions[commission])
```

### Medida 3: Rejection Rate %

Calcula el porcentaje de transacciones rechazadas. DIVIDE evita el error de "dividir entre cero".

```DAX
Rejection Rate % =
    DIVIDE(
        COUNTROWS(FILTER(Transactions, Transactions[status] = "REJECTED")),
        COUNTROWS(Transactions)
    ) * 100
```

---

# Visualizaciones

El dashboard estará compuesto por cuatro gráficos principales.

### 1. Monto total por provincia

* **Tipo de gráfico:** Barras horizontales.
* **Eje X:** Total Amount.
* **Eje Y:** Provincia.

Permitirá identificar las provincias con mayor volumen de dinero transaccionado.

### 2. Evolución del monto por mes o trimestre

* **Tipo de gráfico:** Líneas.
* **Eje X:** Fecha (agrupada por mes o trimestre).
* **Eje Y:** Total Amount.

Permitirá visualizar la evolución de los montos durante el período analizado.

### 3. Distribución de transacciones por canal

* **Tipo de gráfico:** Pastel.
* **Leyenda:** Canal.
* **Valores:** Cantidad de transacciones.

Mostrará la participación de cada canal en el total de transacciones.

### 4. Resumen por tipo de transacción y estado

* **Tipo de visualización:** Matriz.
* **Filas:** Tipo de transacción.
* **Columnas:** Estado.
* **Valores:** Cantidad de transacciones.

Permitirá comparar rápidamente el comportamiento de cada tipo de transacción según su estado.

---

# Segmentadores (Slicers)

El dashboard contará con los siguientes segmentadores interactivos, los cuales filtrarán todas las visualizaciones de la página:

* **Province** (`province`)
* **Channel** (`channel`)

---

# Consideraciones generales

- Todas las visualizaciones responden a los filtros aplicados mediante los slicers.
- La columna **date** está configurada como tipo **Date**.
- Las columnas **amount**, **commission** y **commission_percentage** están configuradas como **Decimal Number**.
- Los montos y las comisiones se muestran con formato de moneda.
- El dashboard se desarrolla en una única página para facilitar la visualización de los indicadores principales por parte del equipo gerencial.
- El diseño descrito en este documento sirve como referencia para garantizar la consistencia del dashboard entre los integrantes del equipo.
