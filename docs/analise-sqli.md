# SQL Injection no login — análise e validação

**Data:** 1 de dezembro de 2026. **Origem:** revisão do código e execução local documentadas nesta entrega. Este relatório não foi produzido por uma sessão do Hermes. **Estado:** SQL Injection mitigado no trecho parametrizado e nos casos testados; versão vulnerável preservada para estudo.

## 1. Contexto e escopo

Laboratório Python com SQLite em memória, três contas fictícias, sem serviço de rede e sem dados reais. Revisados [lab/vulnerable_app.py](../lab/vulnerable_app.py), [app.py](../app.py), [lab/database.py](../lab/database.py) e [tests/test_login.py](../tests/test_login.py). A execução não acessou servidores externos. Não foram avaliadas aplicação web, sessões, infraestrutura ou autenticação de produção.

## 2. Achado e evidência

**SQLI-001 — dados concatenados ao SQL do login.** Na função `login` de `lab/vulnerable_app.py`, a consulta é construída nas linhas 8–14 e executada na linha 15. `username` e `password` tornam-se parte da sintaxe SQL.

No banco fictício, o usuário `alice' -- ` com senha incorreta foi aceito. A sequência fecha a string do nome e comenta a condição da senha. Uma segunda prova, no campo senha, também foi aceita na versão vulnerável. A [saída da comparação](../evidence/comparacao.txt) registra os resultados.

Essas provas demonstram alteração da decisão de autenticação. Não demonstram execução remota, extração de dados reais, destruição de tabelas ou comprometimento de sistema operacional.

## 3. Impacto

| Dimensão | Evidência e limite |
|---|---|
| Confidencialidade | O bypass poderia liberar dados protegidos se existissem funções posteriores; o exemplo só retorna um booleano e não contém dados reais |
| Integridade | A decisão do login foi indevidamente alterada; não foi demonstrada alteração dos registros |
| Disponibilidade | Nenhuma interrupção de serviço foi demonstrada; o apóstrofo legítimo causa erro de consulta na versão vulnerável |

**Impacto contextual: 1 — baixo.** As consequências observadas ficam limitadas ao exercício descartável. Isso não reduz a relevância técnica da falha para uma futura aplicação real.

## 4. Probabilidade

**Probabilidade contextual: 1 — baixa.** O exemplo não oferece caminho remoto e requer execução local no ambiente do estudante. A reprodução do bypass é simples e foi confirmada; facilidade de reprodução não é uma medida da probabilidade de incidente em um serviço real.

Para estimar risco de produção faltariam exposição, ativos, privilégios, controles de autenticação e consequências de um acesso indevido.

## 5. Severidade e prioridade

Pela [matriz didática](../agent/knowledge/security-basics.md), **1 × 1 = 1 — baixa no laboratório atual**. A confiança é alta na existência da concatenação e no comportamento dos casos executados. Não há avaliação de um ambiente externo.

**Prioridade:** substituir a concatenação antes de qualquer reutilização como serviço. A classificação contextual baixa não autoriza publicar o código vulnerável como aplicação em funcionamento.

**Hipótese separada:** se o mesmo defeito protegesse dados sensíveis em uma aplicação pública, sem controles compensatórios, impacto 3 e probabilidade 3 poderiam justificar severidade crítica (9). Essas condições não foram observadas aqui e precisam ser verificadas antes de classificar um caso real. Não foi calculado CVSS.

## 6. Referências

- [CWE-89](https://cwe.mitre.org/data/definitions/89.html): classe da fraqueza identificada.
- [MITRE ATT&CK T1190 — Exploit Public-Facing Application](https://attack.mitre.org/techniques/T1190/): mapeamento condicional para exploração de aplicação pública visando acesso inicial. Não foi observado esse comportamento contra um serviço público neste exercício.
- [OWASP — SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html): orientação de separar a estrutura SQL dos valores.
- [Python — SQLite placeholders](https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries): mecanismo usado na correção.

## 7. Correção

Em `app.py`, função `login`, linhas 11–12, a consulta tem dois placeholders `?` e recebe `(username, password)` como segundo argumento de `execute`. A entrada deixa de controlar a estrutura SQL.

Nenhuma blacklist ou remoção manual de aspas é necessária. O banco de laboratório também usa parâmetros ao inserir as contas. A mudança é local e não exige migração de dados; uma implantação real exigiria revisão do restante do fluxo.

## 8. Validação

Executados com Python 3.14.3 e SQLite 3.50.4:

```console
python -m lab.compare
python -m unittest discover -s tests -v
```

| Caso observado | Vulnerável | Parametrizado |
|---|---|---|
| Credenciais legítimas | Aceita | Aceita |
| Senha incorreta | Recusa | Recusa |
| SQLi no nome | Aceita indevidamente | Recusa |
| SQLi na senha | Aceita indevidamente | Recusa |
| Nome legítimo com apóstrofo | Erro SQL | Aceita |

**10 testes passaram.** Além dos casos acima, a suíte verifica usuário inexistente, campos vazios, Unicode, texto parecido com SQL armazenado legitimamente e preservação da tabela diante de entrada com aparência de outra instrução. Esse último caso foi executado apenas na função parametrizada.

As saídas reais e os hashes SHA-256 dos arquivos testados estão em [testes.txt](../evidence/testes.txt) e [comparacao.txt](../evidence/comparacao.txt). Os hashes identificam os bytes locais testados, não uma auditoria completa. A revisão confirmou parâmetros no caminho avaliado, complementando os testes finitos.

## 9. Risco residual e próximo passo

O risco de SQL Injection foi mitigado no trecho e nos casos avaliados. A versão vulnerável continua intencionalmente disponível para estudo. O armazenamento de senhas em texto puro, inclusive no exemplo corrigido, exige substituição antes de qualquer uso real. Não foram implementados controles de sessão, limitação de tentativas ou uma camada de autorização.

A validação do comportamento do mentor no Hermes permanece pendente da configuração do provedor, conforme o [roteiro](roteiro-hermes.md).

**Pergunta para reflexão:** por que uma conta legítima contendo apóstrofo deve funcionar, enquanto um texto que tenta modificar o SQL precisa ser tratado apenas como um valor?
