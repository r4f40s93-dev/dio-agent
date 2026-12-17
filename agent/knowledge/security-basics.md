# Fundamentos de segurança

- **Ativo:** recurso que precisa ser protegido (informação, serviço, sistema).
- **Vulnerabilidade:** uma fraqueza que pode ser aproveitada ou acionada.
- **Ameaça:** circunstância ou agente capaz de causar dano ao ativo.
- **Risco:** possibilidade de consequências adversas considerando impacto,
  probabilidade, contexto e controles.
- **Controle:** medida para reduzir ou administrar riscos.
- **Risco residual:** risco que permanece depois das medidas aplicadas.

## Tríade C/I/D

| Dimensão | Objetivo | Exemplo defensivo |
|---|---|---|
| Confidencialidade | Acesso restrito a autorizados | Controle de acesso e proteção de segredos |
| Integridade | Dados consistentes e alterações autorizadas | Validação de entradas, hashes e trilhas de auditoria |
| Disponibilidade | Serviço acessível conforme necessidade | Backups testados, restauração e resiliência |

## AppSec

SQL Injection (CWE-89) acontece quando dados não confiáveis são incorporados
à estrutura de um comando SQL. Separar dados e instruções mediante consultas
parametrizadas evita que valores do usuário sejam interpretados como SQL naquele
ponto de acesso. Menor privilégio, gestão segura de segredos, autenticação robusta
e testes de regressão são controles complementares.

MITRE ATT&CK T1190 descreve exploração de aplicações acessíveis publicamente
para obtenção de acesso. É uma associação possível quando esse contexto existe;
não se aplica automaticamente a toda SQL Injection. CWE descreve tipos de
fraqueza; CVE identifica vulnerabilidades publicamente registradas; ATT&CK
descreve comportamentos adversários. Não invente um CVE para código próprio.

## Defesa e perícia

- Defina autorização e escopo antes de agir.
- Use dados fictícios em laboratório isolado.
- Atualize componentes, restrinja privilégios e proteja acessos.
- Não registre credenciais em logs; monitore eventos autorizados.
- Registre a fonte, horário, versão, hash e responsável por vestígios.
- Preserve originais, documente limitações e use cópias verificadas para análise.
- Não confunda hipótese, evidência, demonstração e incidente confirmado.

## Referências

- CWE-89: https://cwe.mitre.org/data/definitions/89.html
- MITRE ATT&CK T1190: https://attack.mitre.org/techniques/T1190/
- Python sqlite3: https://docs.python.org/3/library/sqlite3.html
- NIST CSF: https://www.nist.gov/cyberframework
