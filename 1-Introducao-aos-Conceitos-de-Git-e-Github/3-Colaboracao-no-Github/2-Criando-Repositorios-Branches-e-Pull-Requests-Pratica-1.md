# Criando Repositórios, Branches e Pull Requests — Prática 1

- **Módulo:** 1 — Introdução aos Conceitos de Git e Github
- **Curso:** Colaboração no Github
- **Instrutora:** Aline Antunes (DIO)
- **Duração:** 31:14

---

## Resumo

Aula prática guiando o fluxo completo de criação de repositório local e publicação no GitHub, clonagem, edição/commit/push, criação de *branch* e *merge* local.

## Pontos Principais

- **Criar repositório local e enviar ao GitHub:**
  1. Criar a pasta do projeto (e o `README.md`, por exemplo).
  2. Criar o repositório **vazio** no GitHub com o **mesmo nome** (sem marcar `README` se já existir localmente).
  3. No terminal, dentro da pasta:
     ```bash
     git init
     git add .
     git commit -m "nosso primeiro commit"
     git branch -M main
     git remote add origin <url-do-repositorio>
     git push -u origin main
     ```
- **Por que `main` em vez de `master`:** o termo `master` foi descontinuado no GitHub em favor de `main` como branch principal padrão.
- **Clonar repositório remoto:**
  ```bash
  git clone <url-do-repositorio>
  ```
- **Ciclo de alterações e histórico:**
  - `git status` → verifica arquivos modificados, adicionados ou removidos.
  - `git add .` → prepara as alterações para o commit.
  - `git commit -m "mensagem"` → salva um registro no histórico.
  - `git log` → exibe o histórico de commits (autor, data e mensagem).
  - `git push origin main` → envia os commits locais para o remoto.
- **Branches e merge local:**
  ```bash
  git branch versao01        # cria a branch
  git branch                 # lista as branches locais (destaca a atual)
  git checkout versao01      # alterna para a nova branch
  # ... faz alterações na branch ...
  git checkout main          # volta para a branch principal
  git merge versao01         # mescla as alterações em main
  ```
