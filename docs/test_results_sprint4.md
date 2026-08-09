# Resultados de Prueba — Sprint 4: Pruebas end-to-end del pipeline (NOV-61)

## Objetivo

Ejecutar los casos de prueba definidos en `docs/test_plan.md` sobre el pipeline completo (Python → MongoDB → Power BI) y documentar los resultados con evidencia objetiva.

## Entorno de ejecución

| Item | Valor |
|---|---|
| Fecha | 2026-08-09 |
| Rama | `develop` |
| Dataset | `data/transacciones_novapay.csv` |
| Script | `src/final_exam_bigdata.py` / interfaz web `web/app.py` |

## Resultados

### 1. Prueba Python — PASÓ

`clean_transactions.csv` tiene 14 columnas. Se verificaron 0 nulos en `amount`, `commission` y `payment_method` con:
python -c "import pandas as pd; df = pd.read_csv('src/output/clean_transactions.csv'); print(df[['amount','commission','payment_method']].isnull().sum())"

Resultado: `amount 0`, `commission 0`, `payment_method 0`.

### 2. Prueba MongoDB — PENDIENTE

Bloqueada: falta archivo `.env` con la cadena de conexión a MongoDB Atlas. Solicitado al equipo.

### 3. Prueba Power BI — PENDIENTE

Depende de la Prueba MongoDB.

### 4. Prueba CI — PASÓ

Pipeline más reciente de GitLab en `develop` (`#2744323065`) con estado **Aprobado**.

## Pendiente

- Obtener `.env` de MongoDB Atlas del equipo
- Ejecutar Prueba MongoDB (`count_documents`, 2 aggregation pipelines)
- Ejecutar Prueba Power BI (Total Amount, Rejection Rate %)