tarefas = []

# O loop 'while True' faz o programa rodar infinitamente até usarmos o 'break'
while True:
    print("\n" + "="*30)
    print("      GERENCIADOR DE TAREFAS")
    print("="*30)
    print("1. Adicionar nova tarefa")
    print("2. Listar tarefas atuais")
    print("3. Sair do programa")
    print("="*30)
    
    opcao = input("Escolha uma opção (1-3): ")
    
    if opcao == "1":
        nova_tarefa = input("\nDigite a tarefa: ")
        tarefas.append(nova_tarefa)
        print(f"✓ '{nova_tarefa}' adicionada com sucesso!")
        
    elif opcao == "2":
        print("\n--- SUAS TAREFAS ---")
        if not tarefas:
            print("Nenhuma tarefa cadastrada ainda.")
        else:
            # O 'for' percorre a lista e o 'enumerate' nos dá o número de cada item
            for indice, tarefa in enumerate(tarefas, start=1):
                print(f"{indice}. {tarefa}")
                
    elif opcao == "3":
        print("\nSaindo do gerenciador... Tenha um ótimo dia de trabalho! 🚀")
        break # Encerra o loop e fecha o programa
        
    else:
        print("\n[ERRO] Opção inválida! Escolha de 1 a 3.")