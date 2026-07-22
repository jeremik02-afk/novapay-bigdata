import pandas as pd

df = pd.read_csv("data/transacciones_novapay.csv")

## TASA DE RECHAZO POR CANAL - insumo para Power BI


def rejection_rate_by_channel(df):
    rejected_by_channel = df.groupby("canal")["estado"].apply(
        lambda estado: (estado == "RECHAZADA").mean() * 100
    )

    summary_df = (
        rejected_by_channel.reset_index()
        .rename(columns={"canal": "channel", "estado": "rejection_rate"})
        .sort_values("rejection_rate", ascending=False)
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
            total_transactions=("monto", "count"),
            avg_amount=("monto", "mean"),
            total_amount=("monto", "sum"),
        )
        .reset_index()
        .sort_values("total_amount", ascending=False)
    )

    print("Top 3 provincias por monto total:")
    print(summary.head(3))
    return summary


def pivot_type_channel(df):
    tabla = pd.pivot_table(
        df,
        index="tipo_transaccion",
        columns="canal",
        values=df.columns[0],
        aggfunc="count",
    )
    print(tabla.to_string())
    return tabla


def analysis(df):
    rejection_rate_by_channel(df)
    export_summary(df, "output/channel_summary.csv")
    province_summary(df)
    pivot_type_channel(df)

    return df


df = analysis(df)
