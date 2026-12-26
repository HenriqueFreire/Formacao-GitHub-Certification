# Criando Uma Organização e Teams

Resumo prático de como criar uma **organização** no GitHub, estruturar **equipes (Teams)**, criar um **repositório organizacional** e atribuir **permissões** aos colaboradores.

> **Observação:** é possível compartilhar repositórios diretamente com colegas (administração em nível de equipe) sem criar uma organização, mas a organização facilita a gestão centralizada de vários repositórios e times.

## 1. Criando uma organização

1. Na página inicial do GitHub, clique no ícone **`+`** → **New organization**.
2. Escolha o plano desejado:
   - **Free** — gratuito, com recursos básicos para criar uma organização e testar o fluxo.
   - **Team** e **Enterprise** — planos pagos com recursos adicionais para equipes e empresas.
3. Preencha:
   - **Nome da organização**;
   - **E-mail de contato**;
   - Finalidade (**uso pessoal** ou **instituição**).
4. Conclua a verificação e aceite os termos de serviço.
5. Na tela seguinte, é possível convidar membros imediatamente (por usuário ou e-mail) ou pular para adicioná-los depois via Teams.

### Abas principais da organização
- **Repositories:** repositórios pertencentes à organização.
- **Projects:** quadros e templates de projetos.
- **Packages:** pacotes publicados.
- **Teams:** gerenciamento das equipes.
- **Settings:** configurações gerais (nome, e-mail, descrição, planos, membros e privilégios padrão como *Read*, *Write* ou *Admin*, regras de criação de repositórios privados, *forking* e moderação).

## 2. Criando Teams (equipes)

1. Acesse a aba **Teams** da organização → **New team**.
2. Defina o nome e a descrição da equipe (ex.: `frontend`, `backend`).
3. Configure:
   - **Parent team** *(opcional)*: para criar hierarquia entre times (lembre-se de voltar à página principal de Teams antes de criar uma nova equipe independente, para não criá-la como subtime da anterior).
   - **Visibilidade** (ex.: visível para membros da organização).
   - **Notificações** (ativadas ou desativadas).
4. Clique em **Create team**.

## 3. Criando um repositório e associando equipes

1. Na organização, clique para criar um novo repositório (informando nome, descrição, visibilidade pública ou privada, e opcionalmente `README`, licença e `.gitignore`).
2. Dentro do repositório, acesse **Settings** → **Collaborators and teams** (gerenciamento de acesso).
3. Adicione os Teams criados (ex.: `frontend`, `backend`) e defina a **função/permissão** adequada para cada equipe:
   - **Read:** leitura.
   - **Triage:** triagem e contribuição em Issues e Pull Requests.
   - **Write:** escrita/edição (comum para times de desenvolvimento).
   - **Admin:** administração completa (acesso a todas as configurações e privacidade).
4. Após associar o repositório aos times, é possível abrir cada **Team** e **adicionar membros** específicos — eles herdarão automaticamente o acesso configurado para aquela equipe.
