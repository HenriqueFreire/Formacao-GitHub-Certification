# Issues

- **Módulo:** 1 — Introdução aos Conceitos de Git e Github
- **Curso:** Colaboração no Github
- **Instrutora:** Aline Antunes (DIO)
- **Duração:** 25:33

---

## Resumo

Como utilizar **Issues** no GitHub para reportar bugs, sugerir melhorias, rastrear tarefas e centralizar discussões ligadas a um repositório.

## Pontos Principais

- **Para que servem:** apontar correções de bugs, sugerir melhorias, organizar tarefas e conduzir discussões (podem ser abertas tanto por membros da equipe quanto por colaboradores externos).
- **Criando uma Issue:**
  - Acessar a aba **Issues → New issue**.
  - Definir **título** claro e **descrição** (suporta **Markdown**, links, trechos de código e imagens por *drag and drop*).
  - É possível usar **labels** (ex.: `bug`, `documentation`), **assignees** (responsáveis), **projects**, **milestones** e vincular branches em **development**.
- **Notificações e acompanhamento:** o dono do repositório recebe notificações (inclusive por e-mail) e pode responder/comentar diretamente na conversa.
- **Fechando Issues automaticamente via commit:**
  - Ao incluir uma palavra-chave como `fixes #<id>` (ou `fixed #<id>`) na mensagem de commit, o GitHub vincula o commit à Issue e a fecha automaticamente quando enviado para a branch padrão.
- **Filtros:** Issues resolvidas saem da lista `Open` e ficam consultáveis no filtro `Closed`.
