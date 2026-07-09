# Test Plan – End-to-End Pipeline

## Objetivo

Este documento define los casos de prueba para validar el funcionamiento del pipeline completo del proyecto **NovaPay Panamá S.A.**. Las pruebas se ejecutarán al finalizar el Sprint 4 para verificar que cada etapa del pipeline (Python, MongoDB, Power BI y GitLab CI/CD) funcione correctamente y produzca los resultados esperados.

---

## Caso de Prueba TC-01

**Entorno:** Python (Pipeline de limpieza)

**Descripción:** Verificar que el pipeline genere correctamente el archivo `transacciones_limpias.csv`.

**Datos de entrada:**

- `transacciones_novapay.csv`

**Pasos:**

1. Ejecutar el script `src/final_exam_groupXX.py`.
2. Verificar que se genere el archivo `transacciones_limpias.csv`.

**Resultado esperado:**

El archivo `transacciones_limpias.csv` se genera correctamente y puede abrirse sin errores.

**Criterio de éxito:**

El archivo existe y contiene los datos limpios del pipeline.

---

## Caso de Prueba TC-02

**Entorno:** Python (Pipeline de limpieza)

**Descripción:** Verificar que el archivo `transacciones_limpias.csv` no contenga registros duplicados y que `id_transaccion` sea único.

**Datos de entrada:**

- `transacciones_limpias.csv`

**Pasos:**

1. Abrir el archivo generado.
2. Verificar que no existan filas completamente duplicadas.
3. Verificar que `id_transaccion` no tenga valores repetidos.

**Resultado esperado:**

No existen registros duplicados y todos los identificadores son únicos.

**Criterio de éxito:**

El archivo cumple con las reglas de limpieza establecidas en la Tarea 1.

---

## Caso de Prueba TC-03

**Entorno:** MongoDB

**Descripción:** Verificar que el archivo `transacciones_limpias.csv` se cargue correctamente en la colección `transacciones` de la base de datos `novapay_db`.

**Datos de entrada:**

- `transacciones_limpias.csv`

**Pasos:**

1. Ejecutar el script de carga en MongoDB.
2. Consultar la colección utilizando `count_documents({})`.

**Resultado esperado:**

La cantidad de documentos almacenados coincide con el número de registros del archivo `transacciones_limpias.csv`.

**Criterio de éxito:**

La carga finaliza sin errores y el conteo de documentos es correcto.

---

## Caso de Prueba TC-04

**Entorno:** MongoDB

**Descripción:** Verificar el pipeline de agregación por provincia.

**Datos de entrada:**

- Colección `transacciones`.

**Pasos:**

1. Ejecutar el pipeline de agregación por provincia.
2. Revisar los resultados obtenidos.

**Resultado esperado:**

Se muestra el total de transacciones y la suma del monto para cada provincia.

**Criterio de éxito:**

La consulta devuelve resultados correctamente agrupados por provincia.

---

## Caso de Prueba TC-05

**Entorno:** MongoDB

**Descripción:** Verificar el pipeline de agregación por tipo de transacción para registros con estado `COMPLETADA`.

**Datos de entrada:**

- Colección `transacciones`.

**Pasos:**

1. Ejecutar el pipeline con `$match` y `$group`.
2. Revisar los resultados obtenidos.

**Resultado esperado:**

Se muestra el monto total por tipo de transacción considerando únicamente las transacciones con estado `COMPLETADA`.

**Criterio de éxito:**

La consulta devuelve resultados correctamente agrupados sin errores.

---

## Caso de Prueba TC-06

**Entorno:** Power BI Desktop

**Descripción:** Verificar la carga correcta del dashboard utilizando los archivos de entrada.

**Datos de entrada:**

- `transacciones_limpias.csv`

**Pasos:**

1. Abrir el archivo `.pbix`.
2. Actualizar las fuentes de datos.
3. Verificar que el archivo correctamente.

**Resultado esperado:**

Las tablas aparecen disponibles en el modelo de datos y las visualizaciones muestran información.

**Criterio de éxito:**

No se presentan errores durante la importación ni la actualización de los datos.

---

## Caso de Prueba TC-07

**Entorno:** Power BI Desktop

**Descripción:** Verificar el funcionamiento de los slicers del dashboard.

**Datos de entrada:**

- Dashboard de Power BI.

**Pasos:**

1. Seleccionar una provincia en el slicer.
2. Verificar que todas las visualizaciones se actualicen.
3. Seleccionar un canal en el slicer.
4. Verificar nuevamente que todas las visualizaciones respondan al filtro.

**Resultado esperado:**

Todas las visualizaciones reflejan únicamente la información correspondiente a los filtros seleccionados.

**Criterio de éxito:**

Los slicers de **provincia** y **canal** filtran correctamente todas las visualizaciones del dashboard.

---

## Caso de Prueba TC-08

**Entorno:** GitLab CI/CD

**Descripción:** Verificar la ejecución del pipeline definido en el archivo `.gitlab-ci.yml`.

**Datos de entrada:**

- Repositorio GitLab.
- Archivo `.gitlab-ci.yml`.
- Archivo `requirements.txt`.

**Pasos:**

1. Realizar un `git push` al repositorio.
2. Acceder a la sección **CI/CD > Pipelines** de GitLab.
3. Verificar que el pipeline se ejecute automáticamente.
4. Confirmar que se instalen las dependencias de `requirements.txt`.
5. Confirmar que se ejecute el script de limpieza de la Tarea 1.

**Resultado esperado:**

El pipeline finaliza con estado **Passed** y ejecuta correctamente la etapa configurada.

**Criterio de éxito:**

El pipeline se ejecuta automáticamente al realizar un `push` y finaliza sin errores.

---

## Aprobación

El pipeline se considerará validado cuando los ocho casos de prueba se ejecuten satisfactoriamente y cumplan con los criterios de éxito definidos en este documento.