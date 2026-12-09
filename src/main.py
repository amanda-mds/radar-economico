from datetime import date

from banco import conectar, criar_tabela, ler_indicadores, salvar
from notificacao import enviar_telegram, montar_mensagem
from relatorio import gerar_excel, montar_resumo
from tratar_dados import buscar_todos, tratar_tipos, validar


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
    executar(date(2000, 1, 1), date.today())