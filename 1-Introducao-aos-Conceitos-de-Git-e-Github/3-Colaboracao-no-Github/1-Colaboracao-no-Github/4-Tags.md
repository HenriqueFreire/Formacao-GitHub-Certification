# Tags

- **Módulo:** 1 — Introdução aos Conceitos de Git e Github
- **Curso:** Colaboração no Github
- **Instrutora:** Aline Antunes (DIO)
- **Duração:** 03:23

---

## Resumo

Como usar **tags** no Git e GitHub para marcar versões específicas e estáveis de um projeto de forma organizada.

## Pontos Principais

- **Para que servem:** identificar marcos/versões estáveis no histórico do repositório (ex.: `v1.0`, `v1.1`).
- **Criar uma tag anotada:**
  ```bash
  git tag -a v1.1 -m "Versão 1.1"
  ```
- **Enviar a tag para o repositório remoto:**
  ```bash
  git push origin v1.1
  ```
- **Visualização no GitHub:** as tags enviadas ficam listadas na seção de *Tags* do repositório (junto às *Releases*, vistas na próxima aula).
