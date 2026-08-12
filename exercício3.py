print('Boa noite! Seja bem vindo.')
produto = input('O que você quer comprar? ')
preco = float(input('Qual o valor do produto? R$'))
quantidade = int(input('Quantos você quer? '))
valortot = preco * quantidade
print(f'O total da sua compra é R${valortot:.2f}')
if valortot >= 500:
    print('Compra grande!')
elif valortot >= 200:
    print('Compra média!')
else:
    print('Compra pequena!')        
