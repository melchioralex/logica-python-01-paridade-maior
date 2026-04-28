
x = int(input('Digite um número: ')) #Recebe o primeiro número
y = int(input('Digite mais um número: ')) #Recebe o segundo número

while x<0 or y<0: #Laço para garantir apenas números inteiros positivos
    print('Erro: Digite apenas números inteiros positivos.') #Avisa o erro
    x = int(input('Digite um número: ')) #Pede novamente o primeiro numero
    y = int(input('Digite mais um número: ')) #Pede novamente o segundo número

if x>y: # Condição para definir qual é o maior número
    maior = x
    menor = y
else:
    maior = y
    menor = x

if maior % 2 == 0: #Verifica se o maior número é par
    resultado = (maior * menor)
else:
    resultado = (maior + menor)

print(f'O resultado é: {resultado}') #Apresenta o resultado
