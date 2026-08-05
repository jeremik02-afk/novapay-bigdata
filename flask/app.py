from flask import Flask, render_template

from src.final_exam_bigdata import main

app = Flask(__name__)


@app.route("/")
def home():

    return render_template("index.html")


@app.route("/run_pipeline")
def run_pipeline():

    main()

    return render_template("index.html")


if __name__ == "__main__":

    app.run(debug=True)
