# Laboratório: SQL Injection antes e depois

O exemplo usa a biblioteca padrão do Python 3.10 ou superior, com suporte a SQLite. Não precisa de Flask, banco externo, internet, API ou credenciais reais. Nenhum servidor é iniciado. Cada execução cria um banco em memória e o descarta ao fechar a conexão.

## Arquivos

- [Versão inicial vulnerável](../lab/vulnerable_app.py): preserva o login que concatena entradas ao SQL.
- [app.py](../app.py): versão final com consulta parametrizada.
- [Dados do laboratório](../lab/database.py): três contas inteiramente fictícias.
- [Comparação](../lab/compare.py): executa os mesmos casos nas duas versões.
- [Testes](../tests/test_login.py): verificam comportamento e regressão.

Execute os comandos **na raiz do projeto**, onde estão `app.py` e `AGENTS.md`:

```console
python app.py
python -m lab.compare
python -m unittest discover -s tests -v
```

Se seu ambiente usa `python3` ou `py`, substitua apenas o nome do executável.

## Entenda a falha

Na versão inicial, o usuário fictício `alice' -- ` fecha a string e inicia um comentário SQL. Com senha `errada`, a consulta se torna:

```sql
SELECT username FROM users WHERE username = 'alice' -- ' AND password = 'errada'
```

A verificação da senha deixa de participar da consulta. Esse exemplo demonstra bypass no banco local; não comprova comprometimento de um servidor ou leitura de dados reais.

Na versão final:

```python
query = "SELECT username FROM users WHERE username = ? AND password = ?"
connection.execute(query, (username, password))
```

O driver trata os dois valores como dados. O texto com comentário SQL passa a ser o nome literal procurado. Como essa conta não existe no banco inicial, o login é recusado. Isso também permite o login legítimo de `d'avila`, cujo apóstrofo quebrava a consulta vulnerável.

## Como reproduzir o percurso da aula

Analise primeiro `lab/vulnerable_app.py` com o agente e proponha uma correção. Depois revise `app.py` e repita os mesmos casos. As duas versões ficam preservadas para comparação, sem substituir o arquivo corrigido a cada exercício. Os prompts estão no [roteiro do Hermes](roteiro-hermes.md).

Os testes da versão vulnerável esperam demonstrar a falha. Portanto, uma suíte verde significa que o bypass foi reproduzido naquela versão e bloqueado na corrigida; não significa que a pasta `lab/` inteira seja segura para produção.

## Limites da correção

Senhas em texto puro são uma simplificação deliberada **também na versão parametrizada** para isolar a mudança de SQL. Não use este login em produção. Hash de senhas apropriado, limitação de tentativas, sessões, transporte seguro, autorização e menor privilégio precisam de tratamento próprio.

Um conjunto finito de entradas não prova ausência de toda vulnerabilidade. A conclusão combina revisão da construção da consulta com os testes observados. Consulte a [análise documentada](analise-sqli.md) e as [evidências de execução](../evidence/README.md).
