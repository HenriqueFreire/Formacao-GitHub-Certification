# Chaves de Implementação, SSO do SAML e LDAP

- **Módulo:** 1 — Introdução aos Conceitos de Git e Github
- **Curso:** Autenticações
- **Instrutora:** Aline Antunes (DIO)
- **Duração:** 08:49

---

## Resumo

Continuação dos métodos de autenticação e controle de acesso no GitHub: **chaves de implementação (*deploy keys*)**, **autenticação de dois fatores (2FA)**, **SAML SSO** e **LDAP**.

## Pontos Principais

- **Chaves de implementação (*Deploy Keys*):**
  - Concedem acesso a **repositórios específicos** (ex.: separar acesso de equipes de back-end e front-end).
  - Por padrão dão permissão **apenas de leitura** (maior segurança); escrita precisa ser configurada explicitamente quando necessário.
- **Autenticação de dois fatores (2FA):**
  - Exige uma prova adicional além de usuário e senha (ex.: código enviado ao celular / app autenticador).
  - Vem sendo solicitada de forma gradativa pelo GitHub para proteger as contas.
- **SAML SSO (*Single Sign-On*):**
  - Voltado a **organizações e empresas**, centralizando o controle de acesso por meio de um provedor de identidade (*IdP*), como **Microsoft Entra ID** ou **Okta**.
  - Mais abrangente que *deploy keys* (gerencia recursos da organização de forma centralizada).
- **LDAP:**
  - Protocolo usado em **ambientes corporativos** (como **GitHub Enterprise Server**) para organizar e integrar o controle de acesso a repositórios usando diretórios e contas já existentes.
