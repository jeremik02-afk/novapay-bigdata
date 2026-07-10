import pandas as pd, numpy as np, random
import os
import zipfile

from datetime import datetime, timedelta

random.seed(7)
np.random.seed(7)
n = 1_000_000

canales = ["APP", "WEB", "AGENTE", "ATM"]

tipos = [
    "DEPOSITO",
    "RETIRO",
    "TRANSFERENCIA",
    "PAGO_SERVICIO",
    "PRESTAMO",
    " deposito ",
    "RETIROe",
]

provincias = ["Panama", "Chiriqui", "Colon", "Veraguas", "Herrera", "Los Santos"]

estados = ["COMPLETADA", "PENDIENTE", "RECHAZADA"]

metodos = ["TARJETA", "EFECTIVO", "TRANSFERENCIA_BANCARIA", "BILLETERA_DIGITAL", None]


cols = [
    "id_transaccion",
    "fecha",
    "cliente_id",
    "tipo_transaccion",
    "canal",
    "monto",
    "comision",
    "provincia",
    "estado",
    "metodo_pago",
]


# Generar y escribir en lotes para no saturar memoria con 1M de filas

chunk_size = 100_000

header_escrito = False

for inicio in range(1, n + 1, chunk_size):

    filas = []

    for i in range(inicio, min(inicio + chunk_size, n + 1)):

        fecha = (datetime(2025, 1, 1) + timedelta(days=random.randint(0, 89))).strftime(
            "%Y-%m-%d" if random.random() > 0.25 else "%d/%m/%Y"
        )

        monto = round(random.uniform(5, 3000), 2)

        if random.random() < 0.10:
            monto = f"${monto}"

        if random.random() < 0.06:
            monto = -abs(float(str(monto).replace("$", "")))

        comision = round(random.uniform(0, 15), 2) if random.random() > 0.15 else None

        filas.append(
            [
                i,
                fecha,
                f"CLI{random.randint(1000,50000)}",
                random.choice(tipos),
                random.choice(canales),
                monto,
                comision,
                random.choice(provincias),
                random.choice(estados),
                random.choice(metodos),
            ]
        )

    chunk_df = pd.DataFrame(filas, columns=cols)

    if random.random() < 0.3:

        chunk_df = pd.concat([chunk_df, chunk_df.sample(frac=0.02)], ignore_index=True)

    chunk_df.to_csv(
        "data/transacciones_novapay.csv",
        mode="a",
        index=False,
        header=not header_escrito,
    )

    csv_path = "data/transacciones_novapay.csv"
    zip_path = "data/transacciones_novapay.zip"

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.write(csv_path, os.path.basename(csv_path))

    header_escrito = True

    print(f"Lote escrito hasta registro {min(inicio+chunk_size, n+1)-1}")


print("Dataset listo: ~1,000,000 de registros en transacciones_novapay.csv")
