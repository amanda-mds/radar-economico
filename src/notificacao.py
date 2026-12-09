import os

import requests
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

MODELOS = {
    "dolar": "💵 Dólar: R$ {:.4f}",
    "ipca": "🛒 IPCA: {:.2f}% no mês",
    "selic": "🏦 Selic: {:.2f}% ao ano",
}


def enviar_telegram(texto: str) -> None:
    url = f"https://api.telegram.org/bot{os.environ['TELEGRAM_TOKEN']}/sendMessage"
    resposta = requests.post(
        url,
        json={"chat_id": os.environ["TELEGRAM_CHAT_ID"], "text": texto},
        timeout=30,
    )
    resposta.raise_for_status()


def montar_mensagem(resumo: pd.DataFrame) -> str:
    linhas = ["📊 Radar Econômico", ""]
    for _, item in resumo.iterrows():
        texto = MODELOS[item["indicador"]].format(item["valor"]).replace(".", ",")
        linhas.append(f"{texto} ({item['data']:%d/%m/%Y})")
    return "\n".join(linhas)


if __name__ == "__main__":
    enviar_telegram("Olá! Sou o Radar Econômico 📈")