# exemplo de menu
# \n quebra de linha em texto
opcao = int(input("1 - Somar\n2 - Subtrair\n" 
                  "3 - Multiplicar\n4 - Dividir" 
                  "\nDigite uma opção: "))

#validação de entrada de dados
if opcao <= 0 or opcao >= 5:
    print("\nOpção invalida\n")
else:
    n1 = float(input("Digite o 1° numero: "))
    n2 = float(input("Digite o 2° numero: "))
    
#match-case para apoiar as escolhas dos usuários
    match opcao:
        case 1:
            resultado = n1 + n2
        case 2:
            resultado = n1 - n2
        case 3:
            resultado = n1 * n2
        case 4:
            if n1 > 0 and n2 > 0:
                resultado = n1 / n2
            else:
                resultado = "Não é possível fazer divisão por zero"

    # Lembre-se! Respeite a indentação

    # as variáveis criadas dentro de if, elif, else, match
    # ou qualquer estrutura de sub-loco fica dentro da estrutura
    # o erro no resultado ocorre, porque ele desconhece a variavel

    # Escopo de variáveis:
    # Se as variáveis são utilizadas em bloco principal e sub-loco 
    # precisam ser criadas no escopo OU serem criadas em todos os cenários
    # do sub-bloco

    # [1] Global: é declarada no inicio do código
    #             ou no escopo principal
    # [2] Local: é declarada dentro de um bloco de código (if-else)
         # exemplo: n1, n2 E resultado 

    print(resultado)