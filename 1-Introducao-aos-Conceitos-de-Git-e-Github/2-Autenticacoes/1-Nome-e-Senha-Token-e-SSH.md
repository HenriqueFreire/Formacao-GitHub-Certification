# Nome e Senha, Token e SSH

- **Módulo:** 1 — Introdução aos Conceitos de Git e Github
- **Curso:** Autenticações
- **Instrutora:** Aline Antunes (DIO)
- **Duração:** 05:02

---

## Resumo

Apresentação conceitual dos principais métodos de autenticação no GitHub para operações remotas (como `git push`) e da importância da segurança de contas e repositórios.

## Pontos Principais

- **Por que autenticar:** ao enviar alterações (`git push`) para repositórios remotos, o GitHub solicita autenticação para proteger contas e projetos (especialmente repositórios privados e corporativos).
- **Nome de usuário e senha:** método antigo, hoje **não considerado mais seguro** para operações via Git.
- **Token de acesso pessoal (PAT):** senha especial gerada nas configurações do GitHub e usada no lugar da senha comum durante a autenticação.
- **Chaves SSH:** par de chaves (pública e privada) salvas localmente na pasta `.ssh` do usuário. Permite conectar com segurança sem informar usuário/senha ou token a cada operação; no GitHub cadastra-se a chave pública com um título identificador.
