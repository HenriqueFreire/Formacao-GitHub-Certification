# Recebe o nome da nova branch como entrada
new_branch_name = input()

# Comando Git para criar a nova branch
git_command = "git branch"

# Imprime o comando Git seguido do nome da nova branch recebido como entrada
print(git_command, new_branch_name)
