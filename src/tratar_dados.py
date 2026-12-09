from datetime import date

import pandas as pd
from config import FAIXAS_VALIDAS, INDICADORES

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


def validar(df: pd.DataFrame) -> None:
    if df.isna().any().any():
        raise ValueError("Existem valores vazios nos dados")
    if df.duplicated(subset=["data", "indicador"]).any():
        raise ValueError("Existem datas repetidas para o mesmo indicador")
    for nome, (minimo, maximo) in FAIXAS_VALIDAS.items():
        valores = df.loc[df["indicador"] == nome, "valor"]
        if not valores.between(minimo, maximo).all():
            raise ValueError(f"Valores fora da faixa para {nome}")


if __name__ == "__main__":
    df = tratar_tipos(buscar_todos(date(2000, 1, 1), date.today()))
    validar(df)
    print(f"{len(df)} registros válidos")
    print(df.groupby("indicador")["valor"].describe())