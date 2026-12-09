from datetime import date

from banco import conectar, criar_tabela, salvar
from tratar_dados import buscar_todos, tratar_tipos, validar


def executar(data_inicial: date, data_final: date) -> None:
    df = tratar_tipos(buscar_todos(data_inicial, data_final))
    validar(df)
    with conectar() as conexao:
        criar_tabela(conexao)
        salvar(conexao, df)
    print(f"{len(df)} registros salvos")


if __name__ == "__main__":
    executar(date(2000, 1, 1), date.today())