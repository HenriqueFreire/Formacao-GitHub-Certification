# Nome e Senha e Token — Parte Prática 1

- **Módulo:** 1 — Introdução aos Conceitos de Git e Github
- **Curso:** Autenticações
- **Instrutora:** Aline Antunes (DIO)
- **Duração:** 30:27

---

## Resumo

Demonstração prática de autenticação no GitHub usando **Git Bash**, incluindo criação de repositório de teste, gerenciamento de credenciais no Windows e geração de **Personal Access Token (PAT classic)**.

## Pontos Principais

- **Organização local:** manter uma pasta específica para os repositórios e sempre executar os comandos Git **dentro da pasta do repositório** clonado.
- **Gerenciador de Credenciais (Windows):**
  - Caminho: *Painel de Controle → Contas de Usuário → Gerenciador de Credenciais → Credenciais do Windows*.
  - Após autenticar no GitHub via Git Credential Manager, a credencial fica salva ali; para testar outro método (como token), basta removê-la.
- **Criando um Personal Access Token (PAT classic):**
  1. No GitHub: *Settings → Developer settings → Personal access tokens → Tokens (classic)*.
  2. Definir **nome/nota** descritiva e **prazo de expiração** (ex.: 7, 30, 60 ou 90 dias).
  3. Selecionar apenas os **escopos** necessários ao objetivo do token (repositórios, workflows, gists, etc.).
  4. Copiar e guardar o token com segurança — ele substitui a senha tradicional no momento do `git push`.
- **Fluxo testado na prática:**
  ```bash
  git config --global user.name "Seu Nome"
  git config --global user.email "seu-email@exemplo.com"
  git config --list
  git status
  git add .
  git commit -m "mensagem descritiva"
  git push origin main
  ```
