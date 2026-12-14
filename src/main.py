import argparse
from datetime import date, timedelta

from banco import conectar, criar_tabela, ler_indicadores, salvar
from notificacao import enviar_telegram, montar_mensagem
from relatorio import gerar_excel, montar_resumo
from tratar_dados import buscar_todos, tratar_tipos, validar


DIAS_ATUALIZACAO = 30


def executar(data_inicial: date, data_final: date) -> None:
    df = tratar_tipos(buscar_todos(data_inicial, data_final))
    validar(df)
    with conectar() as conexao:
        criar_tabela(conexao)
        salvar(conexao, df)
        historico = ler_indicadores(conexao)
    caminho = gerar_excel(historico)
    enviar_telegram(montar_mensagem(montar_resumo(historico)))
    print(f"{len(df)} registros salvos. Relatório: {caminho}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Atualiza os indicadores econômicos")
    parser.add_argument(
        "--desde",
        type=date.fromisoformat,
        default=date.today() - timedelta(days=DIAS_ATUALIZACAO),
        help="data inicial no formato AAAA-MM-DD",
    )
    args = parser.parse_args()
    executar(args.desde, date.today())