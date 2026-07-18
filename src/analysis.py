## Aquí se va a desarrollar la Tarea 3 - Análisis con groupby() y resumen ejecutivo (Python). VER PDF DE EXAMEN FINAL PARA VER LOS PASOS.

def generate_analysis(df):
    pass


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
    summary = df.groupby('province').agg(
        total_transactions=('amount', 'count'),
        avg_amount=('amount', 'mean'),
        total_amount=('amount', 'sum')
    ).reset_index().sort_values('total_amount', ascending=False)

    print(summary.head(3))
    return summary
