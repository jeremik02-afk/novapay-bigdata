from contextlib import redirect_stdout
from io import StringIO

import pandas as pd
from flask import Flask, render_template

from src.analysis import run_analysis_pipeline
from src.cleaning import run_cleaning_pipeline
from src.transformation import run_transformation_pipeline

app = Flask(__name__)


@app.route("/")
def home():

    return render_template("index.html")


@app.route("/run_pipeline")
def run_pipeline():

    logs = StringIO()

    with redirect_stdout(logs):

        df = pd.read_csv("data/transacciones_novapay.csv")

        print("CLEANING PIPELINE")

        df = run_cleaning_pipeline(df)

        print("TRANSFORMATION PIPELINE")

        df = run_transformation_pipeline(df)

        print("ANALYSIS PIPELINE")

        df = run_analysis_pipeline(df)

        print("\nPipeline de prueba terminado")

    return render_template("index.html", logs=logs.getvalue())


if __name__ == "__main__":

    app.run(debug=True)
