# Conhecendo as Permissões do GitHub

Resumo dos **5 tipos de permissão em repositórios de organizações** e das **permissões base** configuradas em nível organizacional.

## 1. Os 5 níveis de permissão em repositórios

Nas configurações de um repositório pertencente a uma organização (`Settings` → acesso de colaboradores e Teams), é possível atribuir cinco funções:

| Permissão | O que permite | Perfil indicado |
|---|---|---|
| **Read (Leitura)** | Visualizar e clonar o repositório, sem fazer modificações. | Leitores e observadores do projeto |
| **Triage (Triagem)** | Gerenciar Issues e Pull Requests, sem alterar o código. | Gerentes de projeto / triadores |
| **Write (Escrita / Gravação)** | Clonar, modificar e enviar alterações (*push*) ao repositório. | Desenvolvedores ativos (permissão padrão) |
| **Maintain (Manutenção)** | Gerenciar o repositório sem acesso a ações críticas ou destrutivas. | Gerentes de projeto / mantenedores |
| **Admin (Administração)** | Acesso total ao projeto, incluindo configurações e ações críticas. | Administradores e proprietários |

## 2. Permissões base da organização (Member privileges)

Nas configurações da organização (`Settings` → **Member privileges**), é possível definir a **permissão base (Base permissions)** aplicada a **todos os membros** da organização (excluindo colaboradores externos):

- **No permission (Sem permissão):** membros podem apenas clonar e fazer *pull* de repositórios **públicos**.
- **Read (Leitura):** membros podem clonar e fazer *pull* dos repositórios, sem modificar.
- **Write (Escrita):** membros podem clonar, fazer *pull* e *push* nos repositórios.
- **Admin (Administração):** membros podem clonar, fazer *pull*, *push* e adicionar novos colaboradores.

Essas permissões permitem adaptar o acesso conforme a responsabilidade de cada pessoa ou equipe, mantendo o projeto organizado e seguro.
