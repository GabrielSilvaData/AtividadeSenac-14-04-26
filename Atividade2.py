# Pedir ao usuário/a que informe: 
# A quantidade de caixa em estoque 
# A quantidade solicitada pelo cliente no pedido 
# O peso total do pedido, em kg (apenas os números) 
Quantidade_caixa = float(input('informe a quantidade de caixa em Estoque:'))
Quantidade_Cliente = float(input('informe a quantidade Solicitada:'))
Peso = float(input('informe o peso total do pedido(Kg):'))
#Limite de peso e quantidade de caixa
limite_Peso = 50
Quantidade_caixa = 20
# condições
if Quantidade_caixa >= Quantidade_Cliente and Peso <= Peso:
    print('O pedido foi Liberado !')
else:
    print('O pedido não pode ser enviado. Revise as condições de estoque e transporte')

