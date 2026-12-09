"""Busca uma série de indicador econômico na API SGS do Banco Central."""

import time
from datetime import date, timedelta

import requests

URL_SGS = "https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados"

TENTATIVAS = 3


def buscar_serie(codigo: int, data_inicial: str, data_final: str) -> list[dict]:
    parametros = {
        "formato": "json",
        "dataInicial": data_inicial,
        "dataFinal": data_final,
    }
    for tentativa in range(1, TENTATIVAS + 1):
        try:
            resposta = requests.get(URL_SGS.format(codigo=codigo), params=parametros, timeout=30)
            resposta.raise_for_status()
            return resposta.json()
        except requests.RequestException:
            if tentativa == TENTATIVAS:
                raise
            time.sleep(5 * tentativa)


def dividir_periodo(data_inicial: date, data_final: date, anos: int = 10) -> list[tuple[date, date]]:
    blocos = []
    inicio = data_inicial
    while inicio <= data_final:
        fim = inicio.replace(year=inicio.year + anos) - timedelta(days=1)
        fim = min(fim, data_final)
        blocos.append((inicio, fim))
        inicio = fim + timedelta(days=1)
    return blocos


def buscar_serie_completa(codigo: int, data_inicial: date, data_final: date) -> list[dict]:
    dados = []
    for inicio, fim in dividir_periodo(data_inicial, data_final):
        dados.extend(buscar_serie(codigo, inicio.strftime("%d/%m/%Y"), fim.strftime("%d/%m/%Y")))
    return dados


if __name__ == "__main__":
    selic = buscar_serie(432, "01/11/2026", "07/12/2026")
    print(f"{len(selic)} registros. Último: {selic[-1]}")

    dolar = buscar_serie_completa(1, date(2000, 1, 1), date(2026, 12, 9))
    print(f"{len(dolar)} registros. Primeiro: {dolar[0]} Último: {dolar[-1]}")
