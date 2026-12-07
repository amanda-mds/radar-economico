"""Busca uma série de indicador econômico na API SGS do Banco Central."""

import requests

URL_SGS = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"


def buscar_serie(codigo: int, data_inicial: str, data_final: str) -> list[dict]:
    parametros = {
        "formato": "json",
        "dataInicial": data_inicial,
        "dataFinal": data_final,
    }
    resposta = requests.get(URL_SGS.format(codigo=codigo), params=parametros, timeout=30)
    resposta.raise_for_status()
    return resposta.json()


if __name__ == "__main__":
    selic = buscar_serie(432, "01/11/2026", "07/12/2026")
    print(f"{len(selic)} registros. Último: {selic[-1]}")