# JG360-Tech-Solution — Data Lake Design

## 1. Objetivo

El Data Lake de JG360-Tech-Solution será la capa central de almacenamiento
de datos de la plataforma.

Amazon S3 será utilizado como almacenamiento principal.

La arquitectura estará organizada mediante tres capas:

- Bronze
- Silver
- Gold

Cada capa representa un nivel diferente de procesamiento y calidad.

---

## 2. Arquitectura de capas

```text
                    DATA SOURCES
                         |
                         v
                    BRONZE LAYER
                  Raw / Immutable
                         |
                         v
                    SILVER LAYER
               Cleaned / Standardized
                         |
                         v
                     GOLD LAYER
                Curated / Analytics
3. Bronze Layer
Propósito
Bronze contiene los datos tal como fueron recibidos desde las fuentes,
manteniendo la información original para permitir trazabilidad y
reprocesamiento.
Los datos Bronze no deben ser modificados después de su ingestión.
Características
- Datos originales.
- Inmutables.
- Históricos.
- Trazables.
- Sin transformaciones de negocio.
- Formato inicial conservado cuando sea necesario.
Estructura
bronze/
└── transactions/
    └── ingestion_date=YYYY-MM-DD/
        └── source_file
Ejemplo conceptual:
bronze/transactions/ingestion_date=2026-08-27/
4. Silver Layer
Propósito
Silver contiene datos limpiados, normalizados y estandarizados.
Esta capa será generada mediante procesos ETL ejecutados principalmente
con AWS Glue y PySpark.
Procesos
Los procesos Silver incluirán:
- Eliminación de duplicados.
- Normalización de strings.
- Conversión de tipos.
- Validación de fechas.
- Tratamiento de valores inválidos.
- Tratamiento de valores nulos.
- Normalización de estados.
- Estandarización del esquema.
Formato
Los datasets Silver utilizarán Apache Parquet.
Parquet será utilizado por sus características de almacenamiento columnar
y eficiencia para consultas analíticas.
Estructura
silver/
└── transactions/
    ├── year=YYYY/
    │   ├── month=MM/
    │   │   └── day=DD/
    │   │       └── part-*.parquet
5. Gold Layer
Propósito
Gold contiene datasets preparados específicamente para consumo analítico,
Business Intelligence y Machine Learning.
Los datos Gold no representan necesariamente una copia del dataset Silver.
Son modelos derivados orientados a casos de uso.
Posibles dominios
gold/
├── transaction_analytics/
├── customer_analytics/
├── operational_metrics/
└── ml_features/
6. Formato de datos
Bronze
El formato podrá conservar el formato original de la fuente cuando esto
sea necesario para mantener trazabilidad.
Silver
Apache Parquet
Gold
Apache Parquet
Los datasets analíticos serán optimizados para lectura y consulta.
7. Particionamiento
Las capas Silver y Gold utilizarán particionamiento cuando el volumen y
los patrones de consulta lo justifiquen.
Para transacciones se utilizará inicialmente:
year
month
day
Ejemplo:
silver/transactions/year=2025/month=01/day=15/
El particionamiento se evaluará mediante benchmarks para evitar
sobreparticionamiento.
8. Esquema transaccional
El modelo principal de transacciones estará basado en el siguiente esquema:
Campo	Tipo lógico	Descripción
transaction_id	integer	Identificador de transacción
date	timestamp	Fecha de transacción
client_id	string	Identificador del cliente
transaction_type	string	Tipo de transacción
channel	string	Canal
amount	double	Monto
commission	double	Comisión
province	string	Provincia
status	string	Estado
payment_method	string	Método de pago
quarter	string	Trimestre
amount_range	string	Clasificación del monto
commission_percentage	double	Porcentaje de comisión
is_high_value_transaction	boolean	Indicador de alto valor


9. Data Quality
Antes de promover datos de Bronze a Silver deberán ejecutarse
validaciones de calidad.
Validaciones iniciales:
transaction_id
    → no nulo
    → único

date
    → formato válido

amount
    → numérico
    → >= 0

commission
    → numérico
    → >= 0

status
    → valor permitido

transaction_type
    → valor permitido

channel
    → valor permitido
Los registros que no cumplan las reglas deberán ser identificados y
gestionados mediante una estrategia explícita de datos rechazados.
10. Datos rechazados
Los registros que fallen las validaciones no deberán desaparecer
silenciosamente.
Se utilizará una zona de datos rechazados:
quarantine/
└── transactions/
Los registros rechazados deberán conservar información suficiente para
permitir diagnóstico y reprocesamiento.
11. Trazabilidad
Cada proceso deberá permitir identificar:
source
    ↓
ingestion
    ↓
bronze
    ↓
silver
    ↓
gold
Los procesos deberán registrar metadatos como:
- execution_id
- ingestion_timestamp
- source
- processing_timestamp
- pipeline_version
12. Idempotencia
Los procesos de ingestión y transformación deberán diseñarse para
permitir ejecuciones repetibles sin generar duplicación de datos.
La ejecución de un pipeline no deberá depender de eliminar manualmente
toda la información anterior.
13. Retención
La estrategia de retención será definida posteriormente considerando:
- Volumen.
- Costos.
- Necesidades de auditoría.
- Reprocesamiento.
- Requisitos del proyecto.
No se eliminarán datos automáticamente sin una política documentada.
14. Seguridad
El acceso al Data Lake deberá utilizar IAM.
Principios:
- Least Privilege.
- Separación de responsabilidades.
- No utilizar credenciales hardcodeadas.
- No almacenar secretos en Git.
- Cifrado de datos.
- Acceso controlado por roles.
15. Cost Optimization
La arquitectura deberá considerar el costo de:
- Almacenamiento S3.
- Requests.
- Consultas Athena.
- Procesamiento Glue.
- Logs.
- Machine Learning.
Las consultas analíticas deberán evitar escanear datos innecesarios.
El particionamiento y Parquet serán utilizados cuando aporten beneficios
reales de rendimiento y costo.
16. Arquitectura final
                         SOURCES
                            |
                            v
                     +-------------+
                     |   INGEST    |
                     +------+------+
                            |
                            v
                     +-------------+
                     | S3 BRONZE   |
                     | RAW         |
                     +------+------+
                            |
                            v
                     +-------------+
                     | AWS GLUE    |
                     | PYSPARK     |
                     +------+------+
                            |
                   +--------+--------+
                   |                 |
                   v                 v
              DATA QUALITY      QUARANTINE
                   |
                   v
             +-------------+
             | S3 SILVER   |
             | PARQUET     |
             +------+------+
                    |
                    v
             +-------------+
             | GLUE CATALOG|
             +------+------+
                    |
                    v
             +-------------+
             |   ATHENA    |
             +------+------+
                    |
                    v
             +-------------+
             |  S3 GOLD    |
             +------+------+
                    |
              +-----+-----+
              |           |
              v           v
           POWER BI    ML / AI
