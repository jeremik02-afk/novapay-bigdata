## Aquí se van a importar los módulos cleaning, transformation y analysis y tiene una función `main()` que ejecuta el pipeline en orden.

from cleaning import clean_data
from transformation import transform_data
from analysis import generate_analysis


def main():
    df = None

    df = clean_data(df)
    df = transform_data(df)
    df = generate_analysis(df)


if __name__ == "__main__":
    main()