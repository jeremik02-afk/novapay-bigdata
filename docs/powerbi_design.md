# Diseño de Power BI

## Objetivo

Este documento define el diseño del modelo de datos y del dashboard ejecutivo para el proyecto **NovaPay Panamá S.A.** antes de comenzar su implementación en Power BI.

---

# Tabla principal

La tabla principal del modelo de datos será **Transactions**, la cual provendrá del archivo **transacciones_limpias.csv** generado durante el pipeline de limpieza y transformación en Python.

---

# Modelo de datos

La tabla **Transactions** estará compuesta por las siguientes columnas y sus respectivos tipos de datos en Power BI.


| Columna | Descripción | Tipo de dato en Power BI |
|---------|-------------|--------------------------|
| id_transaccion | Identificador único de la transacción | Whole Number |
| fecha | Fecha de la transacción convertida al formato Date | Date |
| cliente_id | Código identificador del cliente | Text |
| tipo_transaccion | Tipo de operación realizada (DEPOSITO, RETIRO, TRANSFERENCIA, PAGO_SERVICIO, PRESTAMO) | Text |
| canal | Canal utilizado para la transacción (APP, WEB, AGENTE, ATM) | Text |
| monto | Monto de la transacción en USD limpio y convertido a valor numérico | Decimal Number |
| comision | Comisión asociada a la transacción en USD, con valores nulos tratados | Decimal Number |
| provincia | Provincia de Panamá asociada a la transacción | Text |
| estado | Estado de la transacción (COMPLETADA, PENDIENTE, RECHAZADA) | Text |
| metodo_pago | Método utilizado para realizar la transacción, con valores nulos reemplazados | Text |
| trimestre | Trimestre de la transacción generado a partir de la fecha (ejemplo: T1-2025) | Text |
| rango_monto | Clasificación del monto según su valor (BAJO, MEDIO, ALTO) | Text |
| comision_porcentaje | Porcentaje calculado de comisión respecto al monto de la transacción | Decimal Number |
| es_transaccion_alta | Indica si la transacción tiene monto mayor o igual a 500 y estado COMPLETADA | True/False |

---

# Columnas utilizadas en el dashboard

El dashboard utilizará las siguientes columnas:

| Columna          | Uso                                                                                                       |
| ---------------- | --------------------------------------------------------------------------------------------------------- |
| fecha            | Mostrar la evolución temporal de los montos mediante el gráfico de líneas.                                |
| provincia        | Representar el monto total por provincia y servir como segmentador (slicer).                              |
| canal            | Mostrar la distribución de transacciones por canal y servir como segmentador (slicer).                    |
| tipo_transaccion | Mostrar el resumen por tipo de transacción en la matriz.                                                  |
| estado           | Mostrar el estado de las transacciones en la matriz y calcular el porcentaje de transacciones rechazadas. |
| monto            | Calcular el monto total y alimentar las visualizaciones relacionadas con montos.                          |
| comision         | Calcular la comisión promedio mediante una medida DAX.                                                    |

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

* **Tipo de gráfico:** Barras.
* **Eje X:** Provincia.
* **Valores:** Total Amount.

Permitirá identificar las provincias con mayor volumen de dinero transaccionado.

### 2. Evolución del monto por mes o trimestre

* **Tipo de gráfico:** Líneas.
* **Eje X:** Fecha (agrupada por mes o trimestre).
* **Valores:** Total Amount.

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

* **Provincia** (`provincia`)
* **Canal** (`canal`)

---

# Consideraciones generales

* Todas las visualizaciones deberán responder a los filtros aplicados mediante los slicers.
* La columna **fecha** deberá configurarse como tipo **Date**.
* Las columnas **monto**, **comision** y **comision_porcentaje** deberán configurarse como **Decimal Number**.
* Los montos y comisiones deberán mostrarse con formato de moneda.
* El dashboard se desarrollará en una única página para facilitar la visualización de los indicadores principales por parte del equipo gerencial.
* El diseño descrito en este documento deberá utilizarse como referencia durante la construcción del dashboard para garantizar consistencia entre los integrantes del equipo.
