#guards: são condições adicionais
# apoiar a situação para intervalo de valores

idade = int(input("Digite a sua idade: "))

match idade:
    case x if x < 18:
        print("Menor de idade")
    case x if x >= 18:
        print("Maior de idade")


# guards: x if < 18