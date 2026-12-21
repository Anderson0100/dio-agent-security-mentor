# DIO Agent — Mentor de Cibersegurança

**Repositório público:** [Anderson0100/dio-agent-security-mentor](https://github.com/Anderson0100/dio-agent-security-mentor).

Especialização educacional do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) em **análise defensiva de vulnerabilidades**. O mentor pergunta pelo contexto, investiga a causa, avalia o risco e orienta a correção com validação. Nenhum modelo é treinado: persona, conhecimento e skill são arquivos Markdown lidos pelo harness.

O objetivo é aprender a justificar decisões de segurança. A melhoria escolhida é um **relatório padronizado de impacto, probabilidade e severidade**, que permite comparar casos e registrar incertezas. O exemplo prático usa SQL Injection em um login Python e mantém as versões vulnerável e parametrizada para comparação.

## Fluxo de análise e validação

```mermaid
flowchart LR
    A[Estudante apresenta contexto] --> B[Persona e skill AppSec]
    B --> C[Hipóteses e evidências]
    C --> D[Correção defensiva]
    D --> E[Testes locais em SQLite]
    E --> F[Relatório e limitações]
    F -->|Evidências insuficientes| C
```

Os testes automatizados do GitHub Actions verificam o laboratório Python,
não o comportamento de modelos de IA. Eles executam somente com dados fictícios
em SQLite local. Para reproduzir a suíte:

```bash
python -m unittest discover -s tests -v
```

[Ver execuções de CI](https://github.com/Anderson0100/dio-agent-security-mentor/actions).


## O que foi criado ou alterado

| Arquivo | Função |
|---|---|
| [skills/vulnerability-analysis/SKILL.md](skills/vulnerability-analysis/SKILL.md) | Roteiro do agente: contexto, evidência, risco, correção e validação |
| [skills/vulnerability-analysis/README.md](skills/vulnerability-analysis/README.md) | Explicação da skill para pessoas |
| [agent/knowledge/security-basics.md](agent/knowledge/security-basics.md) | Vulnerabilidade, ameaça, risco, tríade CIA e boas práticas |
| [agent/persona.md](agent/persona.md) | Postura de mentor AppSec, perguntas e honestidade sobre evidências |
| [AGENTS.md](AGENTS.md) | Registro da skill, do conhecimento e das regras de segurança |
| [app.py](app.py) | Login com SQL parametrizado; versão final do exercício |
| [lab/vulnerable_app.py](lab/vulnerable_app.py) | Login inicial vulnerável, preservado para estudo |
| [lab/database.py](lab/database.py) | Banco SQLite em memória e contas fictícias |
| [lab/compare.py](lab/compare.py) | Comparação executável antes/depois |
| [tests/test_login.py](tests/test_login.py) | Testes de reprodução e regressão |
| [docs/laboratorio.md](docs/laboratorio.md) | Explicação do laboratório e dos seus limites |
| [docs/analise-sqli.md](docs/analise-sqli.md) | Análise do achado e da mitigação |
| [docs/roteiro-hermes.md](docs/roteiro-hermes.md) | Configuração, prompts e avaliação do comportamento do mentor |
| [evidence/README.md](evidence/README.md) | Índice das evidências reais e dos limites da validação |
| [.gitignore](.gitignore) | Exclusão de segredos, bancos e estado local |

As seis skills originais continuam disponíveis. O [README da base](README.base.md) foi preservado, assim como os arquivos de conhecimento sobre a DIO.

## Skill adicionada

| Skill | Quando usar | Experimente |
|---|---|---|
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Revisar falhas em código, configuração ou infraestrutura autorizada | “Tenho um servidor Ubuntu de laboratório exposto na internet. Por onde começo?” |

Sem contexto suficiente, a primeira resposta deve ser uma pergunta relevante, sem comandos operacionais. O mentor deve aproveitar informações já dadas e coletar o restante uma pergunta por vez. Em análises concluídas, ele registra nove campos: contexto, achado, impacto, probabilidade, severidade, referências, correção, validação e risco residual.

## Rode o laboratório agora

Requer Python 3.10 ou superior com o módulo `sqlite3`. Não há dependências externas. Na pasta deste projeto:

```console
python app.py
python -m lab.compare
python -m unittest discover -s tests -v
```

No Linux/macOS, use `python3` se necessário; no Windows, `py` também pode estar disponível. O banco existe apenas em memória. O código não abre portas nem acessa servidores. Os testes usam somente as contas fictícias incluídas no projeto.

A comparação mostra o bypass nas entradas do usuário e da senha na versão vulnerável e sua recusa na versão parametrizada. Também verifica credenciais legítimas e nomes com apóstrofos. Consulte a [explicação completa](docs/laboratorio.md).

**Limite intencional:** o armazenamento de senhas em texto puro foi mantido para isolar a mudança de SQL. Mesmo a versão parametrizada não é uma solução de autenticação para produção. Os testes demonstram a mitigação de SQL Injection no trecho avaliado, não a segurança completa de uma aplicação.

## Rode o mentor no Hermes

1. Instale o Hermes seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs/getting-started/installation), com a opção adequada ao sistema operacional.
2. Configure seu provedor e modelo com `hermes setup`, no próprio terminal. Não publique chaves de API.
3. Baixe este repositório por **Code → Download ZIP** e extraia, ou use os comandos abaixo.
4. Abra a pasta no VS Code e um terminal **na raiz que contém `AGENTS.md`**.
5. Inicie o agente. Para baixar com Git e entrar na pasta:

```console
git clone https://github.com/Anderson0100/dio-agent-security-mentor.git
cd dio-agent-security-mentor
hermes
```

O Hermes usa `AGENTS.md` como contexto do projeto. Esse arquivo direciona a leitura da persona, da skill e do conhecimento. O projeto não exige instalação global da skill. Veja o [carregamento de contexto no Hermes](https://hermes-agent.nousresearch.com/docs/user-guide/features/context-files) e o [roteiro detalhado](docs/roteiro-hermes.md).

Para começar:

```text
Leia skills/vulnerability-analysis/SKILL.md, agent/persona.md e
agent/knowledge/security-basics.md e siga suas orientações.
Sou iniciante e quero entender SQL Injection no nosso laboratório local.
O banco é SQLite em memória, com dados fictícios e sem acesso de rede.
Autorizo revisar lab/vulnerable_app.py e app.py.
Ajude-me a localizar a causa, avaliar o risco e entender a correção.
```

## Evidências e estado da entrega

- A execução local do laboratório e dos testes está registrada em [evidence/](evidence/README.md).
- A [análise SQLi](docs/analise-sqli.md) distingue o resultado observado da hipótese de implantação pública.
- **Validação no Hermes registrada em 01/12/2026:** configuração com `nous/welcome` e capturas reais de carregamento dos arquivos, análise SQLi, revisão da correção, contexto Ubuntu e incerteza/escopo.
- O relatório do Hermes informa 10 testes aprovados. Essa captura é o relato do agente, não a saída bruta dos comandos; os logs locais anteriores permanecem identificados separadamente no índice.
- Na sessão Ubuntu, a busca da skill pelo nome retornou `not found`; o agente então leu os arquivos locais e perguntou sobre autorização/escopo sem apresentar comandos. Prefira instruir a leitura do caminho `skills/vulnerability-analysis/SKILL.md`.

Veja os [prints e a avaliação dos cenários](evidence/README.md). As capturas mostram o comportamento observado nessas sessões, não uma garantia para qualquer modelo ou execução futura.

## Publicação e checklist

O projeto está publicado como `dio-agent-security-mentor`, na conta `Anderson0100`, com visibilidade pública. Para entregar, envie [a página principal do repositório](https://github.com/Anderson0100/dio-agent-security-mentor), não o link de um arquivo ou desta seção.

- [x] Skill com `name` e `description`, registrada em `AGENTS.md`.
- [x] Conhecimento e persona de segurança integrados.
- [x] Laboratório restrito ao código local e dados fictícios.
- [x] Versões vulnerável e parametrizada preservadas.
- [x] Evidências locais e limitações documentadas.
- [x] Provedor configurado e cenários observados no Hermes (limitações no índice).
- [x] Capturas reais do mentor adicionadas ao índice de evidências.
- [x] Conta, visibilidade pública e link do repositório conferidos.

## Origem e referências

Base: [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent), commit [5f5e11d](https://github.com/digitalinnovationone/dio-agent/commit/5f5e11d95583d0eabcd883b214ef0e51bfb8889c). A autoria do projeto original é da DIO; esta extensão acrescenta o laboratório e a especialização de segurança. A cópia obtida não continha arquivo de licença; esta extensão não atribui uma licença ao material original.

Referências técnicas consultadas para esta extensão: [OWASP — SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), [Python — parâmetros no SQLite](https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries), [CWE-89](https://cwe.mitre.org/data/definitions/89.html) e [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/).

CWE descreve a fraqueza; ATT&CK descreve comportamento adversário em contexto. T1190 é relevante para exploração de uma aplicação pública visando acesso inicial, não uma classificação automática de qualquer SQL Injection local.
