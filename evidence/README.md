# Evidências

Esta pasta separa execução observada de validação ainda pendente.

| Evidência | Origem | O que comprova |
|---|---|---|
| [comparacao.txt](comparacao.txt) | Saída real de `python -m lab.compare` | Diferença de comportamento entre as duas consultas |
| [testes.txt](testes.txt) | Saída real de `python -m unittest discover -s tests -v` | Resultado dos testes de regressão do laboratório |

Os arquivos de saída registram a data, as versões de Python/SQLite e o comando. Eles não são prints nem uma execução do Hermes. A interpretação está em [docs/analise-sqli.md](../docs/analise-sqli.md).

**Pendente:** configurar o provedor do Hermes, executar os quatro cenários do [roteiro](../docs/roteiro-hermes.md) e registrar as respostas/capturas reais. Nenhuma conversa de modelo foi simulada como evidência.
