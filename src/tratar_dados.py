from datetime import date

import pandas as pd

from buscar_indicador import buscar_serie_completa
from config import INDICADORES


def buscar_todos(data_inicial: date, data_final: date) -> pd.DataFrame:
    tabelas = []
    for nome, codigo in INDICADORES.items():
        df = pd.DataFrame(buscar_serie_completa(codigo, data_inicial, data_final))
        df["indicador"] = nome
        tabelas.append(df)
    return pd.concat(tabelas, ignore_index=True)


def tratar_tipos(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["data"] = pd.to_datetime(df["data"], format="%d/%m/%Y")
    df["valor"] = pd.to_numeric(df["valor"])
    return df


if __name__ == "__main__":
    df = tratar_tipos(buscar_todos(date(2024, 1, 1), date.today()))
    print(df.head())
    df.info()