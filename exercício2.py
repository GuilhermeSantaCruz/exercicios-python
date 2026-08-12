print('-- Escola Aluno aprendiz --')

n1 = float(input('Informe primeira nota: '))
n2 = float(input('Informe a segunda nota: '))
n3 = float(input('Informe a terceira nota: '))
media = (n1 + n2 + n3) / 3
if media >= 7:
    print(f'A sua média foi {media:.1f} e você foi APROVADO!')
elif media >= 5:
    print(f'A sua média foi {media:.1f} e você está de RECUPERAÇÃO! ') 
else:
    print(f'A sua média foi {media:.1f} e você está REPROVADO! ')    