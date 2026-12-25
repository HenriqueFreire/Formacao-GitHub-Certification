# SSH — Parte Prática 2

- **Módulo:** 1 — Introdução aos Conceitos de Git e Github
- **Curso:** Autenticações
- **Instrutora:** Aline Antunes (DIO)
- **Duração:** 20:34

---

## Resumo

Demonstração prática de geração de **par de chaves SSH**, cadastro da chave pública no GitHub e troca da URL remota de **HTTPS** para **SSH** em um repositório local.

## Pontos Principais

- **Por que usar SSH:** facilita autenticar com segurança (inclusive ao usar múltiplas contas no mesmo computador) sem precisar informar usuário/senha ou token a cada `git push`.
- **Gerar par de chaves:**
  ```bash
  ssh-keygen
  ```
  - As chaves são salvas na pasta `.ssh` do usuário.
  - É gerado um par: **chave privada** (nunca compartilhar) e **chave pública** (`.pub`, que é cadastrada no GitHub).
  - É possível definir uma *passphrase* (senha da chave) para segurança extra ou deixar em branco para praticidade.
- **Cadastrar no GitHub:** adicionar o conteúdo da chave pública (`.pub`) nas configurações de chaves SSH da conta (se a conta já usar 2FA, o GitHub solicitará o código de verificação).
- **Trocar o remoto de HTTPS para SSH:**
  - Se o repositório foi clonado via HTTPS, o `git push` continuará tentando HTTPS até que a URL remota seja atualizada para o endereço SSH (`git@github.com:...`):
  ```bash
  git remote set-url origin git@github.com:usuario/repositorio.git
  ```
- **Primeira conexão:** ao executar `git push origin main` pela primeira vez via SSH, confirmar com `yes` para confiar no host e enviar os commits.
