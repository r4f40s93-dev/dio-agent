# Análise técnica do laboratório

**Escopo:** código fictício fornecido no projeto. Não houve acesso a servidor
real ou prova de exploração.

## Antes da correção

- Evidência: `laboratorio/app_vulneravel.py`, função `ilustrar_consulta`:
  entrada de nome e senha concatenadas na estrutura SQL.
- CWE-89: separação inadequada entre instrução e dados não confiáveis.
- Mecanismo: se a string fosse executada em um banco, a entrada poderia
  mudar a interpretação da consulta, comprometendo a autenticação.
- ATT&CK: T1190 somente seria pertinente se a falha estivesse em aplicação
  publicamente acessível sendo explorada para acesso inicial; não é o caso
  deste exemplo local.
- C/I/D: confidencialidade e integridade potencialmente afetadas se acessos
  indevidos ocorrerem; disponibilidade depende de privilégios e contexto.
- Impacto potencial alto (3) em uma hipótese de aplicação real com dados
  sensíveis. Probabilidade indeterminada sem contexto de implantação.
  Severidade pendente; não se atribui uma nota fictícia à execução inexistente.
- Confiança alta no padrão de concatenação observado; impacto e exposição
  de ambiente real não demonstrados.

## Correção

`laboratorio/app.py` usa consulta parametrizada para procurar o usuário
e comparação de resumo de senha, sem incluir senha no SQL. O SQLite é
criado em memória com uma conta fictícia. O sal fixo serve somente como
ilustração didática; uma autenticação de produção exige sal aleatório
por conta, gestão de credenciais e controles adicionais.

## Depois

Testes de login válido e inválido, nome com apóstrofo, entrada vazia,
limites e preservação dos dados. A validação local demonstra o comportamento
dos casos exercitados, não uma auditoria completa ou segurança de produção.

## Melhoria: relatório comparável

A skill exige as justificativas de impacto e probabilidade e usa I × P.
Não inventa uma pontuação quando faltam dados. Exemplo hipotético, separado
do teste: um achado com impacto 3 e probabilidade 2 justificados receberia
pontuação 6 (alta). A classificação não equivale ao CVSS.

Fontes: [CWE-89](https://cwe.mitre.org/data/definitions/89.html),
[ATT&CK T1190](https://attack.mitre.org/techniques/T1190/) e
[sqlite3](https://docs.python.org/3/library/sqlite3.html).
