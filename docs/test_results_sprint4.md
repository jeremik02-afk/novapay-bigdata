# Resultados de Pruebas - Sprint 4

## Caso de Prueba TC-01

**Entorno:** Python (Pipeline de limpieza)

**Resultado:** APROBADO

`clean_transactions.csv` generado con 14 columnas y 0 valores nulos en `amount`, `commission` y `payment_method`.

---

## Caso de Prueba TC-03

**Entorno:** MongoDB

**Resultado:** APROBADO

`count_documents({})` retorna 939,777 documentos, coincidiendo exactamente con las filas de `clean_transactions.csv`.

**Evidencia:** captura de Compass/Atlas mostrando el conteo, y captura de terminal con el conteo del CSV.

---

## Caso de Prueba TC-04

**Entorno:** MongoDB

**Resultado:** APROBADO

Pipeline de agregación por provincia (`$group` sobre `province`, sumando `amount`) ejecutado sin errores. Retorna resultados correctamente agrupados para las 6 provincias (Los Santos, Colón, Panamá, Herrera, Chiriquí, Veraguas).

**Evidencia:** captura de resultados en Atlas Data Explorer.

---

## Caso de Prueba TC-05

**Entorno:** MongoDB

**Resultado:** APROBADO

Pipeline de agregación por tipo de transacción (`$match` con `status: "COMPLETED"`, luego `$group` por `transaction_type`, sumando `amount`) ejecutado sin errores.

**Nota:** el `test_plan.md` original especifica el valor de estado como `COMPLETADA`; el valor real almacenado en la colección es `COMPLETED` (en inglés). Se usó el valor real de los datos para la prueba.

**Evidencia:** captura de resultados en Atlas Data Explorer.

---

## Caso de Prueba TC-06

**Entorno:** Power BI Desktop

**Resultado:** APROBADO (tras corrección de 2 defectos)

Se verificó que `Total Amount` y `Rejection Rate %` del dashboard coincidieran con los valores calculados en Python sobre `clean_transactions.csv`.

**Defectos encontrados y corregidos:**

1. La consulta `channel_summary` apuntaba a la ruta `data/channel_summary.csv`, archivo que ya no existe en esa ubicación (fue movido a `output/` en un commit reciente del pipeline CI). Se corrigió el origen de la consulta en Power Query para apuntar a `output/channel_summary.csv`.
2. La consulta `Transactions` tenía un paso duplicado de conversión de tipo (`Tipo cambiado3`) sobre la columna `date`, que fallaba al convertir parte de las fechas y descartaba silenciosamente ~211,000 filas antes del filtro por trimestre. Se corrigió usando conversión de tipo con configuración regional explícita (Inglés Estados Unidos), lo cual resolvió la pérdida de filas.

**Comparación final (Q1 2025):**

| Métrica | Power BI | Python |
|---|---|---|
| Total Amount | 1.41 mil M | 1,412,684,524.96 |
| Rejection Rate % | 33.32 | 33.32333... |
| Total transacciones | 939,777 | 939,777 |

**Evidencia:** captura del dashboard corregido, captura de terminal con el cálculo en Python.

---

## Caso de Prueba TC-CI

**Entorno:** GitLab CI/CD

**Resultado:** APROBADO

El pipeline más reciente en la rama `develop` muestra estado `passed` en la última ejecución.

**Evidencia:** captura de GitLab.

---

## Resumen

| Caso de prueba | Componente | Resultado |
|---|---|---|
| TC-01 | Python | ✅ Aprobado |
| TC-03 | MongoDB (count) | ✅ Aprobado |
| TC-04 | MongoDB (agregación por provincia) | ✅ Aprobado |
| TC-05 | MongoDB (agregación por tipo) | ✅ Aprobado |
| TC-06 | Power BI | ✅ Aprobado (2 defectos corregidos) |
| TC-CI | GitLab CI/CD | ✅ Aprobado |

Todos los casos de prueba definidos en `docs/test_plan.md` para el pipeline completo (Python → MongoDB → Power BI → CI/CD) se ejecutaron y aprobaron satisfactoriamente. Se identificaron y corrigieron 2 defectos de configuración en el dashboard de Power BI durante el proceso de validación.