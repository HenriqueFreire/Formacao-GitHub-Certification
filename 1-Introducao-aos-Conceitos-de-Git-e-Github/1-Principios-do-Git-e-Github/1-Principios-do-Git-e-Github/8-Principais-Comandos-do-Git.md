# Principais Comandos do Git

- **Módulo:** 1 — Introdução aos Conceitos de Git e Github
- **Curso:** Príncipios do Git e Github
- **Instrutora:** Aline Antunes (DIO)
- **Duração:** 15:34

---

## Resumo

Visão geral dos comandos Git mais usados no dia a dia para versionamento local e sincronização com repositórios remotos no GitHub.

## Comandos Principais

| Comando | Função |
| :--- | :--- |
| `git init` | Inicia um novo repositório Git no diretório local. |
| `git clone <url>` | Clona um repositório remoto para a máquina local. |
| `git add .` | Adiciona alterações ao índice (*stage*) preparando-as para o commit. |
| `git commit -m "mensagem"` | Grava as alterações adicionadas no histórico com uma mensagem descritiva. |
| `git status` | Mostra o estado atual dos arquivos (modificados, adicionados, removidos). |
| `git log` | Exibe o histórico de commits do repositório. |
| `git branch` | Lista as *branches* locais e destaca a atual. |
| `git checkout <branch>` | Alterna para a *branch* especificada. |
| `git merge <branch>` | Mescla as alterações da *branch* informada na *branch* atual. |
| `git pull` | Atualiza o repositório local trazendo alterações do remoto. |
| `git push <remote> <branch>` | Envia commits locais para o repositório remoto (ex.: `git push -u origin main`). |
| `git remote -v` | Lista os repositórios remotos configurados e suas URLs. |
| `git remote add <nome> <url>` | Adiciona um repositório remoto com um nome (ex.: `origin`). |
| `git fetch` | Baixa alterações do remoto **sem** fazer *merge* automático. |
| `git reset <arquivo>` | Desfaz a preparação (*unstage*) de alterações antes do commit. |
| `git rm <arquivo>` | Remove o arquivo do repositório (incluído no próximo commit). |
| `git diff` | Mostra as diferenças de alterações ainda não adicionadas ao índice. |
