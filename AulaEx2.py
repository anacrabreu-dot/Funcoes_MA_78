#Função que recebe parâmetro mas não retorna valor (imprime na tela)
def multi(a, b):
    print('Produto:', a * b)

multi(3,4)#exemplo de função que possui outros parâmetros, portanto será realizado a conta com esses valores.

a = int(input('Entre com o primeiro valor:'))
b = int(input('Entre com o segundo valor:'))

multi(a, b)

#Esta função está executando 2 funções, multiplicar e exibir o resultado na tela.