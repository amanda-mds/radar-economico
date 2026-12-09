import os

import pandas as pd

import psycopg
from dotenv import load_dotenv

load_dotenv()


def conectar() -> psycopg.Connection:
    return psycopg.connect(os.environ["DATABASE_URL"])


def criar_tabela(conexao: psycopg.Connection) -> None:
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS indicadores (
            data DATE NOT NULL,
            indicador VARCHAR(20) NOT NULL,
            valor NUMERIC(12, 4) NOT NULL,
            PRIMARY KEY (data, indicador)
        )
    """)


def salvar(conexao: psycopg.Connection, df: pd.DataFrame) -> None:
    with conexao.cursor() as cursor:
        cursor.executemany(
            """
            INSERT INTO indicadores (data, indicador, valor)
            VALUES (%s, %s, %s)
            ON CONFLICT (data, indicador) DO UPDATE SET valor = EXCLUDED.valor
            """,
            df[["data", "indicador", "valor"]].itertuples(index=False),
        )


def ler_indicadores(conexao: psycopg.Connection) -> pd.DataFrame:
    linhas = conexao.execute(
        "SELECT data, indicador, valor FROM indicadores ORDER BY indicador, data"
    ).fetchall()
    df = pd.DataFrame(linhas, columns=["data", "indicador", "valor"])
    df["valor"] = df["valor"].astype(float)
    return df


if __name__ == "__main__":
    with conectar() as conexao:
        criar_tabela(conexao)