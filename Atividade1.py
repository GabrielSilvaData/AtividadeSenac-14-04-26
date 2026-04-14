#Insira as notas dos Bimestres
Primeiro_Bimestre = float(input('Digite a nota no 1° Bimestre:'))
Segundo_Bimestre = float(input('Digite a nota no 2° Bimestre:'))
Terceiro_Bimestre = float(input('Digite a nota no 3° Bimestre:'))
Quarto_Bimestre = float(input('Digite a nota no 4° Bimestre:'))
#Faça a soma e divisão das notas
media= (Primeiro_Bimestre + Segundo_Bimestre + Terceiro_Bimestre + Quarto_Bimestre) /4
# adicione condições
if media >= 7:
    print('Aprovado')
elif media >= 5:
    print('Recuperação')
else:
    print('Reprovado')


