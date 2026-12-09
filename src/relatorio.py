from datetime import date
from pathlib import Path

import pandas as pd
from openpyxl.styles import Font
from openpyxl.worksheet.worksheet import Worksheet

from banco import conectar, ler_indicadores

PASTA_RELATORIOS = Path(__file__).resolve().parent.parent / "reports"


def montar_resumo(df: pd.DataFrame) -> pd.DataFrame:
    ultimos = df.sort_values("data").groupby("indicador").tail(1)
    return ultimos[["indicador", "data", "valor"]].reset_index(drop=True)


def formatar_aba(aba: Worksheet) -> None:
    formatos = {"data": "DD/MM/YYYY", "valor": "0.0000"}
    for coluna in aba.iter_cols():
        cabecalho = coluna[0]
        cabecalho.font = Font(bold=True)
        aba.column_dimensions[cabecalho.column_letter].width = 14
        formato = formatos.get(cabecalho.value)
        if formato:
            for celula in coluna[1:]:
                celula.number_format = formato
    aba.freeze_panes = "A2"


def gerar_excel(df: pd.DataFrame) -> Path:
    PASTA_RELATORIOS.mkdir(exist_ok=True)
    caminho = PASTA_RELATORIOS / f"radar_{date.today().isoformat()}.xlsx"
    with pd.ExcelWriter(caminho, engine="openpyxl") as planilha:
        montar_resumo(df).to_excel(planilha, sheet_name="Resumo", index=False)
        for nome, dados in df.groupby("indicador"):
            dados[["data", "valor"]].to_excel(planilha, sheet_name=nome, index=False)
        for aba in planilha.book.worksheets:
            formatar_aba(aba)
    return caminho


if __name__ == "__main__":
    with conectar() as conexao:
        df = ler_indicadores(conexao)
    print(gerar_excel(df))