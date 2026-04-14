#Escolha forma de Pagamento
valor = float(input('Informe o valor:'))
print("""
ESCOLHA A FORMA DE PAGAMENTO:
1- À vista (10% de desconto)
2- Pix (sem alteração)
3- Débito (5% de acréscimo)
4- Crédito (8% de acréscimo)
5- Cheque (12% de acréscimo)
""" )

opcao = int(input('Escolha uma das opções:'))
desconto = 0

match opcao:
    case 1:
        desconto = valor * 0.10
        print('---Pagamento à vista---')
    case 2:
        desconto = 0
        print('---Pagamento no Pix---')
    case 3:
        desconto = valor * 0.05
        print('---Pagamento no Débito---')
    case 4:
        desconto = valor * 0.08
        print('---Pagamento no Crédito---')
    case 5:
        desconto = valor * 0.12
        print('---Pagamento no Cheque---')
    case _:
        print('Opção inválida !')

if opcao == 1:
    valor_final = valor - desconto
    print(f'Valor original: R$ {valor:.2f}')
    print(f'Valor final: R$ {valor_final:.2f}')

elif opcao == 2:
    valor_final = valor
    print(f'Valor original: R$ {valor:.2f}')
    print(f'Valor final: R$ {valor_final:.2f}')

elif opcao in [3, 4, 5]:
    valor_final = valor + desconto
    print(f'Valor original: R$ {valor:.2f}')
    print(f'Valor final: R$ {valor_final:.2f}')

else:
    print('Por Favor, Informe uma das opções acima !')