# Resultados de Prueba — Sprint 3: Rendimiento de carga a MongoDB (`batch_size`)

## Objetivo

Medir el tiempo de inserción de 1,000,000 de documentos en MongoDB usando distintos valores de `batch_size` (10,000 / 25,000 / 50,000), para que el equipo elija el tamaño de lote por defecto de `MongoLoader.load_in_batches()` con base en datos y no en suposiciones.

## Entorno de ejecución

| Ítem | Valor |
|---|---|
| Fecha | 2026-08-04 |
| Rama | `feature/mongo-batch-size-benchmark` (sobre `develop`) |
| Dataset | `data/transacciones_novapay.csv` (primeros 1,000,000 registros) |
| MongoDB | `mongodb-community@7.0` local, `localhost:27017`, base `novapay_db` |
| Colección | `transactions_benchmark` (colección temporal y aislada; no afecta la colección `transactions` de producción; se elimina al finalizar la prueba) |
| Script | `mongo/benchmark_batch_size.py` |

## Método

Para cada `batch_size` se limpia la colección de prueba, se cargan los 1,000,000 documentos con `MongoLoader.load_in_batches()` y se mide:

- **Tiempo total**: con `time.time()` alrededor de la carga completa de los 1,000,000 documentos.
- **Tiempo promedio por lote**: promedio de la duración de cada llamada individual a `insert_many()`.

## Resultados

| `batch_size` | N.º de lotes | Tiempo total (s) | Tiempo promedio por lote (s) |
|---|---|---|---|
| 10,000 | 100 | 11.07 | 0.0767 |
| 25,000 | 40 | 8.96 | 0.1448 |
| 50,000 | 20 | 9.10 | 0.2902 |

## Análisis

El tiempo total baja al pasar de 10,000 a 25,000 documentos por lote (menos *round trips* de red hacia MongoDB), pero al pasar de 25,000 a 50,000 el tiempo total vuelve a subir levemente, porque cada `insert_many()` individual tarda casi el doble (0.29 s vs 0.14 s) y ese costo ya no se compensa con menos llamadas de red. `batch_size=25,000` obtuvo el mejor tiempo total (8.96 s):

- ~19% más rápido que 10,000 (11.07 s).
- ~2% más rápido que 50,000 (9.10 s).

## Decisión

Se fija `batch_size=25000` como valor por defecto de `MongoLoader.load_in_batches()` en `mongo/load_batches.py`. Este valor ya era el usado por defecto en el código; el benchmark confirma con datos que es la elección correcta para futuras cargas en producción.

**Estado:** ✅ APROBADO
