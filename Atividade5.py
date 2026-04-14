# Entrada de dados
nota1 = float(input('Digite a primeira nota: '))
nota2 = float(input('Digite a segunda nota: '))
sub = float(input('Digite a nota substitutiva (-1 se não fez): '))

# Verificar substituição
if sub != -1:
    if nota1 < nota2:
        nota1 = sub
    else:
        nota2 = sub

# Cálculo da média
media = (nota1 + nota2) / 2

# Situação
if media >= 6:
    print('Aprovado')
elif media >= 3:
    print('Em recuperação')
else:
    print('Reprovado')

# Resultado final
print(f'Média: {media:.2f}')