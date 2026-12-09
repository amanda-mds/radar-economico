import pandas as pd
import pytest

from tratar_dados import validar


def criar_df(valor: float = 10.0) -> pd.DataFrame:
    return pd.DataFrame({
        "data": pd.to_datetime(["2024-01-01", "2024-01-02"]),
        "valor": [valor, valor],
        "indicador": ["selic", "selic"],
    })


def test_dados_validos_passam():
    validar(criar_df())


def test_valor_vazio_falha():
    df = criar_df()
    df.loc[0, "valor"] = None
    with pytest.raises(ValueError, match="vazios"):
        validar(df)


def test_data_duplicada_falha():
    df = criar_df()
    df.loc[1, "data"] = df.loc[0, "data"]
    with pytest.raises(ValueError, match="repetidas"):
        validar(df)


def test_valor_fora_da_faixa_falha():
    with pytest.raises(ValueError, match="faixa"):
        validar(criar_df(valor=99.0))