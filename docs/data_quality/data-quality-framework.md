JG360-Tech-Solution — Data Quality Framework
Objetivo
Implementar un framework automatizado para validar la calidad de los datos
antes de promover información entre las capas del Data Lake.
Pipeline
                SOURCE
                   |
                   v
                BRONZE
                   |
                   v
            DATA QUALITY
                   |
          +--------+--------+
          |                 |
          v                 v
       VALID             INVALID
          |                 |
          v                 v
       SILVER           QUARANTINE
          |
          v
        GOLD
Principios
1. Automatización
Las validaciones deben ejecutarse automáticamente.
2. Reproducibilidad
La misma entrada debe producir el mismo resultado.
3. Observabilidad
Cada ejecución debe generar métricas y logs.
4. Trazabilidad
Cada registro inválido debe poder relacionarse con una regla.
5. Fail Fast
Los errores críticos deben detener la promoción del dataset.
6. No Silent Failures
Ningún registro inválido debe desaparecer sin explicación.
Resultado esperado
Cada ejecución deberá producir:
execution_id
dataset
execution_timestamp
total_records
valid_records
invalid_records
dq_pass_rate
dq_fail_rate
pipeline_status
Ejemplo explicativo
Una ejecución de:
1,000,000 records
podría producir métricas como:
total_records = 1,000,000
valid_records = 998,500
invalid_records = 1,500
dq_pass_rate = 99.85%
dq_fail_rate = 0.15%
pipeline_status = PASS
El ejemplo anterior es únicamente ilustrativo y no representa resultados
reales del proyecto.
Versionado
El framework será versionado junto con el pipeline.
Cambios en reglas deberán reflejarse en el Data Contract.
