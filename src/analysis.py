import pandas as pd


def rejection_rate_by_channel(df):
    rejected_by_channel = df.groupby("canal")["estado"].apply(
        lambda estado: (estado == "RECHAZADA").mean() * 100
    )

    summary_df = (
        rejected_by_channel.reset_index()
        .rename(columns={"estado": "tasa_rechazo"})
        .sort_values("tasa_rechazo", ascending=False)
        .reset_index(drop=True)
    )

    return summary_df


def export_summary(df, path):
    summary_df = rejection_rate_by_channel(df)
    summary_df.to_csv(path, index=False)
    return summary_df


def province_summary(df):
    summary = (
        df.groupby("provincia")
        .agg(
            total_transacciones=("monto", "count"),
            monto_promedio=("monto", "mean"),
            monto_total=("monto", "sum"),
        )
        .reset_index()
        .sort_values("monto_total", ascending=False)
    )

    print("\n--- Top 3 provincias por monto total ---")
    print(summary.head(3))
    return summary


def pivot_type_channel(df):
    tabla = pd.pivot_table(
        df,
        index="tipo_transaccion",
        columns="canal",
        values="id_transaccion",
        aggfunc="count",
    )

    print("\n--- Tabla cruzada de tipos de transacción por canal ---")
    print(tabla.to_string())
    return tabla


def run_analysis_pipeline(df):
    rejection_rate_by_channel(df)
    export_summary(df, "output/channel_summary.csv")
    province_summary(df)
    pivot_type_channel(df)

    return df
