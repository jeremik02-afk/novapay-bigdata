import pandas as pd


def rejection_rate_by_channel(df):
    rejected_by_channel = df.groupby("channel")["status"].apply(
        lambda status: (status == "REJECTED").mean() * 100
    )

    summary_df = (
        rejected_by_channel.reset_index()
        .rename(columns={"status": "rejection_rate"})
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
        df.groupby("province")
        .agg(
            total_transactions=("amount", "count"),
            average_amount=("amount", "mean"),
            total_amount=("amount", "sum"),
        )
        .reset_index()
        .sort_values("total_amount", ascending=False)
    )

    print("\n--- Top 3 provincias por monto total ---")
    print(summary.head(3))
    return summary


def pivot_type_channel(df):
    tabla = pd.pivot_table(
        df,
        index="transaction_type",
        columns="channel",
        values="transaction_id",
        aggfunc="count",
    )

    print("\n--- Tabla cruzada de tipos de transacción por canal ---")
    print(tabla.to_string())
    return tabla


def run_analysis_pipeline(df):

    print("\n")
    print("=" * 70)
    print("ANALYSIS PIPELINE")
    print("=" * 70)

    rejection_rate_by_channel(df)

    export_summary(df, "output/channel_summary.csv")

    print("\nSe exportó el resumen de la tasa de rechazo a la carpeta output.")

    province_summary(df)

    pivot_type_channel(df)

    return df
