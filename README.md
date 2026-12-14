# Radar Econômico

Robô em Python que coleta diariamente indicadores econômicos do Banco Central (Selic, IPCA e dólar), valida os dados, salva em PostgreSQL, gera relatório em Excel, envia um resumo pelo Telegram e alimenta um dashboard no Power BI. Roda sozinho todo dia útil com GitHub Actions.

![Dashboard](dashboard/painel.png)

## Arquitetura

```mermaid
flowchart LR
    A[API SGS<br>Banco Central] --> B[Python<br>coleta + validação]
    B --> C[(PostgreSQL<br>Neon)]
    C --> D[Relatório Excel]
    C --> E[Resumo no Telegram]
    C --> F[Dashboard Power BI]
    G[GitHub Actions<br>dias úteis 19h] -.agenda.-> B
```

## Tecnologias

- **Python 3.14**: requests, pandas, psycopg, openpyxl, python-dotenv
- **PostgreSQL** (Neon na nuvem)
- **pytest** para testes
- **GitHub Actions** para agendamento
- **Power BI** com medidas em DAX
- **Telegram Bot API**

## Destaques técnicos

- **Séries longas:** a API do Banco Central limita consultas a 10 anos, então o período é dividido em blocos automaticamente.
- **Resiliência:** retry com backoff quando a API falha.
- **Validação de dados:** checagem de nulos, duplicatas e faixas de valores antes de salvar.
- **Carga idempotente:** upsert (`ON CONFLICT`), então rodar duas vezes não duplica dados.
- **Carga incremental:** por padrão busca só os últimos 30 dias, e `--desde` faz a carga completa.
- **Segurança:** credenciais em `.env` e GitHub Secrets, nunca no código.
- **CI:** os testes rodam antes de cada execução, e o robô não roda se algum falhar.

## Como rodar

```bash
git clone https://github.com/amanda-mds/radar-economico.git
cd radar-economico
python -m venv .venv
.venv\Scripts\activate        # Linux/Mac: source .venv/bin/activate
python -m pip install -r requirements.txt
```

Copie o `.env.example` para `.env` e preencha a URL do banco e os dados do bot do Telegram.

```bash
python src/main.py                     # atualiza os últimos 30 dias
python src/main.py --desde 2000-01-01  # carga completa do histórico
python -m pytest                       # roda os testes
```

## Estrutura

```
radar-economico/
├── .github/workflows/   # agendamento no GitHub Actions
├── dashboard/           # arquivo Power BI e print
├── src/
│   ├── buscar_indicador.py   # coleta na API do BCB (blocos + retry)
│   ├── tratar_dados.py       # tratamento e validação com pandas
│   ├── banco.py              # conexão e upsert no PostgreSQL
│   ├── relatorio.py          # relatório Excel
│   ├── notificacao.py        # envio pelo Telegram
│   ├── config.py             # indicadores e faixas válidas
│   └── main.py               # orquestra o pipeline
└── tests/               # testes com pytest
```

## Próximos passos

- Incluir as expectativas do Boletim Focus (API Olinda)
- Adicionar logs estruturados
- Alertar no Telegram quando um indicador variar além de um limite

## Autora

**Amanda Monteiro** · [LinkedIn](https://www.linkedin.com/in/amanda-monteiro-ba0958378/)