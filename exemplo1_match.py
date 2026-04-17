opcao = int(input("Digite uma opção: "))

match opcao:
    case 1:
        print("Opção 1")
    case 2:
        print("Opção 2")
    case 3:
        print("Opção 3")
    case _:
        print("Opcção Inválida")

# ou

if opcao == 1:
    print("Opção 1")
elif opcao == 2:
    print("Opção 2")
elif opcao == 3:
    print("Opção 3")
else:
    print("Opção Inválida")