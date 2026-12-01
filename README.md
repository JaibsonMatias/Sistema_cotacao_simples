# Sistema de Cotação de Moedas em Python
[![Quality](https://github.com/JaibsonMatias/Sistema_cotacao_simples/actions/workflows/quality.yml/badge.svg)](https://github.com/JaibsonMatias/Sistema_cotacao_simples/actions/workflows/quality.yml)

Aplicação desktop que consulta a cotação de uma moeda em relação ao real brasileiro usando uma API externa.

## Tecnologias

- Python 3;
- Requests;
- PySimpleGUI;
- AwesomeAPI para consulta da cotação.

## Instalação

Crie um ambiente virtual e instale as dependências:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install requests PySimpleGUI
```

No Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install requests PySimpleGUI
```

## Execução

```bash
python3 main.py
```

Digite o código da moeda, como `USD`, para consultar a cotação em reais.

## Estrutura

- `main.py`: interface gráfica e fluxo da aplicação;
- `cotacao.py`: função responsável pela chamada à API e leitura do valor.

## Próximas melhorias

- adicionar timeout à requisição;
- tratar erros de rede de forma específica;
- validar o código antes da consulta;
- exibir data e horário da cotação;
- criar arquivo `requirements.txt` para reproduzir o ambiente.

## Contribuição

Consulte [`CONTRIBUTING.md`](CONTRIBUTING.md) para o padrão de commits e orientações de contribuição.
