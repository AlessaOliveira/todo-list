import json
from utils.funcoes import carregar_tarefas, salvar_tarefas

tarefas = carregar_tarefas()

def mostrar_tarefas():
    print("\nTarefas:")
    for i, t in enumerate(tarefas, 1):
        print(f"{i}. {t}")

def adicionar_tarefa():
    tarefa = input("Digite a nova tarefa: ")
    tarefas.append(tarefa)
    salvar_tarefas(tarefas)
    print("Tarefa adicionada com sucesso!")

def remover_tarefa():
    mostrar_tarefas()
    indice = int(input("Número da tarefa a remover: ")) - 1
    if 0 <= indice < len(tarefas):
        tarefas.pop(indice)
        salvar_tarefas(tarefas)
        print("Tarefa removida.")
    else:
        print("Número inválido.")

while True:
    print("\n1. Ver tarefas\n2. Adicionar tarefa\n3. Remover tarefa\n4. Sair")
    opcao = input("Escolha: ")

    if opcao == "1":
        mostrar_tarefas()
    elif opcao == "2":
        adicionar_tarefa()
    elif opcao == "3":
        remover_tarefa()
    elif opcao == "4":
        break
    else:
        print("Opção inválida.")
