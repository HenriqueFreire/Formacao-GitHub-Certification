# Trabalhando de Forma Eficiente com Markdown — Parte 2

- **Módulo:** 1 — Introdução aos Conceitos de Git e Github
- **Curso:** Formatação com Markdown
- **Instrutora:** Aline Antunes (DIO)
- **Duração:** 45:21

---

## Resumo

Construção prática de um **README de perfil** completo no GitHub combinando Markdown e tags HTML embutidas: títulos centralizados, GIFs, emojis, links, ícones de tecnologias, tabela de certificados e cards do **GitHub Readme Stats**.

## Pontos Principais

- **Abrindo o editor online (`github.dev`):** pressionar `.` (ponto) dentro do repositório ou escolher *github.dev* na seta ao lado do ícone de edição.
- **Alinhamento e HTML embutido:**
  - Markdown puro não centraliza conteúdo nem controla dimensões de imagem; para isso combinam-se tags HTML como `<h2 align="center">`, `<p align="center">` e `<img src="..." width="100px">`.
- **Personalização do perfil:**
  - **GIFs / imagens:** `![texto](url)` ou `<img src="url">`.
  - **Emojis:** podem ser copiados diretamente ou inseridos via *shortcodes* suportados pelo GitHub.
  - **Links de contato:** `[LinkedIn](url)` e afins.
  - **Ícones de tecnologias:** obtidos em catálogos de ícones/SVG (ex.: *Devicon*), agrupados dentro de `<p align="center">` sem quebras de linha em branco para ficarem lado a lado.
  - **Tabela de cursos/certificados:** tabela Markdown com nome do curso e link direto para o certificado.
- **GitHub Readme Stats:**
  - Cards dinâmicos e gratuitos de estatísticas de commits, PRs, Issues e linguagens mais usadas (`github-readme-stats`).
  - Basta substituir o parâmetro `username=<seu-usuario>` e escolher o tema desejado (ex.: `theme=dracula`).
- **Observação:** o perfil é pessoal — pode ser mais minimalista ou mais visual; o essencial é dominar a sintaxe Markdown para documentar bem projetos.
