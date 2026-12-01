# Fundamentos de segurança para o mentor

## Vulnerabilidade, ameaça e risco

- **Vulnerabilidade:** fraqueza no código, configuração ou processo que pode ser explorada. Exemplo: entrada do usuário concatenada ao SQL.
- **Ameaça:** agente, evento ou circunstância capaz de causar dano. Exemplo: alguém tentando usar aquela entrada para burlar o login.
- **Risco:** possibilidade de a ameaça explorar a vulnerabilidade e gerar consequências no contexto avaliado. Depende de impacto, exposição, condições e controles.

Uma falha pode existir mesmo sem exploração observada. Uma suspeita de exploração não comprova comprometimento. A ausência de falhas em um teste não prova segurança completa.

## Confidencialidade, integridade e disponibilidade

| Dimensão | O que proteger | Pergunta útil |
|---|---|---|
| Confidencialidade | Acesso aos dados apenas por quem deve vê-los | Que informação alguém poderia ler? |
| Integridade | Dados e operações contra mudanças indevidas | Que decisão ou dado poderia ser alterado? |
| Disponibilidade | Acesso ao serviço quando necessário | A falha poderia interromper ou degradar o serviço? |

Um bypass de login compromete uma decisão de autenticação. Ele não comprova automaticamente leitura de todos os dados, exclusão de tabelas ou execução de comandos no sistema operacional.

## Matriz didática de risco contextual

Esta é uma convenção deste projeto, não CVSS. Os níveis são qualitativos, sem porcentagem ou previsão estatística. Avalie impacto e probabilidade separadamente.

| Valor | Impacto | Probabilidade de um incidente no cenário |
|---|---|---|
| 1 — baixo | Consequência restrita a dados fictícios descartáveis ou perda pequena e reversível | Acesso restrito, sem caminho remoto demonstrado, ou barreiras relevantes |
| 2 — médio | Exposição ou alteração limitada de dados reais, ou interrupção recuperável de função relevante | Caminho plausível, mas exige condições ou acesso adicionais |
| 3 — alto | Acesso privilegiado amplo, dados sensíveis em escala ou interrupção essencial | Caminho acessível, poucas precondições e controles insuficientes, com evidência que sustente a avaliação |

Use a maior consequência sustentada entre as dimensões de impacto; não some C, I e D. Registre premissas e confiança. Se faltar contexto essencial, mantenha a classificação indeterminada.

**Severidade contextual = impacto × probabilidade.**

| Impacto ↓ / Probabilidade → | 1 | 2 | 3 |
|---|---|---|---|
| 1 | 1 — baixa | 2 — baixa | 3 — média |
| 2 | 2 — baixa | 4 — média | 6 — alta |
| 3 | 3 — média | 6 — alta | 9 — crítica |

Priorize risco alto e crítico, considerando também exposição e urgência operacional. Não invente prazo de correção sem conhecer o serviço. Uma falha em laboratório pode ter risco contextual baixo e ainda assim precisar ser corrigida antes de qualquer implantação. Reprodução fácil e probabilidade de incidente são avaliações diferentes.

## SQL Injection e correção

SQL Injection ocorre quando entrada controlável passa a modificar a estrutura de uma consulta. No SQLite de Python, escreva `WHERE username = ?` e forneça o valor separadamente em uma tupla. A consulta e os parâmetros chegam separados ao driver. [Python: placeholders](https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries).

Não monte a string primeiro para só depois chamar `execute`. Validação de entrada ajuda regras de negócio, mas não substitui parâmetros. Nomes de tabelas e colunas não são valores parametrizáveis: quando dinâmicos, selecione-os de uma lista fechada controlada pela aplicação. [OWASP: prevenção de SQL Injection](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html).

**CWE-89** identifica a classe da fraqueza. **MITRE ATT&CK T1190 — Exploit Public-Facing Application** descreve exploração de aplicação exposta para acesso inicial. Não é sinônimo universal de SQL Injection e não deve ser atribuído a todo teste local. Fontes: [CWE-89](https://cwe.mitre.org/data/definitions/89.html) e [T1190](https://attack.mitre.org/techniques/T1190/).

## Boas práticas complementares

- Use o menor privilégio necessário no banco e nos serviços.
- Armazene senhas com algoritmo apropriado para senhas e salt, por bibliotecas mantidas; não em texto puro. Consulte a [orientação da OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) antes de escolher parâmetros.
- Separe segredos do código e das evidências publicadas. Use somente dados fictícios neste laboratório.
- Mantenha dependências e sistema atualizados; confirme versões e avisos do fornecedor antes de associar CVEs.
- Reduza serviços e interfaces expostas, valide autorização e use proteção adequada ao transporte e às sessões.
- Registre eventos úteis sem guardar senhas ou tokens. Prepare backup e recuperação antes de mudanças interruptivas.
- Teste a correção com entradas legítimas e adversas. Registre limitações e mantenha regressões no desenvolvimento.

As consultas parametrizadas do laboratório tratam SQL Injection; os demais controles continuam sendo assuntos separados.
