# Criando Nosso Codespace — Parte 2

- **Módulo:** 2 — Produtos do Github
- **Curso:** Github Codespace
- **Instrutora:** Aline Antunes (DIO)
- **Duração:** 06:57

---

## Resumo

Execução de aplicações e páginas web diretamente no **GitHub Codespaces** usando o terminal integrado (`python -m http.server`) e a extensão **Live Server**, com encaminhamento automático de portas (*Ports*), além da exclusão do Codespace ao finalizar o uso.

## Pontos Principais

- **Servindo via terminal:**
  ```bash
  python -m http.server
  ```
  - O Codespaces detecta automaticamente a porta (ex.: `8000`) e exibe a aba **Ports** com o endereço encaminhado, visibilidade (privada por padrão) e opção de abrir no navegador.
- **Servindo com Live Server:** clicar com o botão direito no `index.html` e abrir com a extensão instalada também expõe automaticamente a nova porta na aba **Ports**.
- **Uso com qualquer linguagem:** o mesmo conceito de execução/servidor vale para Python, Java, C#, Node.js, etc.
- **Boas práticas ao encerrar:** excluir (**Delete**) o Codespace quando não for mais utilizá-lo para liberar armazenamento e evitar consumo desnecessário da cota.
