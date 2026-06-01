def calculadora_interativa():
    while True:
        # Exibe o menu de opções
        print("\n--- MENU DE OPERAÇÕES ---")
        print("1: Soma")
        print("2: Subtração")
        print("3: Multiplicação")
        print("4: Divisão")
        print("0: Sair")
        
        # Recebe a opção do usuário
        opcao = input("Digite o número para a operação correspondente: ")
        
        # Verifica se o usuário quer sair
        if opcao == "0":
            print("Encerrando o programa. Até mais!")
            break
            
        # Verifica se a opção é válida
        if opcao not in ["1", "2", "3", "4"]:
            print("Essa opção não existe. Tente novamente.")
            continue  # Volta para o início do menu
            
        # Se a opção for válida, pede os dois números
        try:
            num1 = float(input("Digite o primeiro valor: "))
            num2 = float(input("Digite o segundo valor: "))
        except ValueError:
            print("Erro: Por favor, digite apenas números válidos.")
            continue

        # Executa a operação correspondente
        if opcao == "1":
            resultado = num1 + num2
            print(f"Resultado da Soma: {resultado}")
        elif opcao == "2":
            resultado = num1 - num2
            print(f"Resultado da Subtração: {resultado}")
        elif opcao == "3":
            resultado = num1 * num2
            print(f"Resultado da Multiplicação: {resultado}")
        elif opcao == "4":
            if num2 != 0:
                resultado = num1 / num2
                print(f"Resultado da Divisão: {resultado}")
            else:
                print("Erro: Não é possível dividir por zero.")

# Executa a função
calculadora_interativa()
