pedidos = []
total = 0

while True:
    print("\n===== TECHFOOD =====")
    print("1 - Novo Pedido")
    print("2 - Relatório")
    print("3 - Encerrar")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        while True:
            print("\n--- Cardápio ---")
            print("1 - X-Burguer (15)")
            print("2 - Refrigerante (6)")
            print("3 - Batata (10)")
            print("4 - X-bacon + Coca (22)")
            print("5 - X-Salada + Coca(20)")
            print("6 - Combo amigos + Refri (30)")
            print("0 - Finalizar pedido")

            opcao_pedido = input("Escolha: ")

            if opcao_pedido == "1":
                pedidos.append("X-Burguer")
                total += 15
                print("Adicionado X-Burguer")

            elif opcao_pedido == "2":
                pedidos.append("Refrigerante")
                total += 6
                print("Adicionado Refrigerante")

            elif opcao_pedido == "3":
                pedidos.append("Batata")
                total += 10
                print("Adicionado Batata")
                
            elif opcao_pedido == "4":
                pedidos.append("X-Bacon + Coca")
                total += 22
                print("adicionado X-Bacon + Coca")
                
            elif opcao_pedido == "5":
                pedidos.append("X-Salada + Coca")
                total +=20
                print("Adicionado X-Salada + Coca")
            elif opcao_pedido == "6":
                pedidos.append ("Combo Amigos + Refri")
                total +=30
                print("Adicionado Combo Amigos + Refri")
                
                
            elif opcao_pedido == "0":
                break

            else:
                print("Opção inválida!")

    elif opcao == "2":
        print("\n===== RELATÓRIO =====")
        print("\n Itens Pedidos: ")
        
        
        
        for pedido in pedidos:
            print("-", pedido)
            
            
            
        print(f"\nTotal: R$ {total:.2f}")    
        

    elif opcao == "3" :
        print("Encerrando o sistema...")
        break

    else:
        print("Opção inválida! Tente novamente.")