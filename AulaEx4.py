#função que retorna mais de um valor (tupla)- tupla é um vetor para o python e é uma constante

def operacoes (n1, n2):
    return n1 * n2, n1 + n2, n1 - n2

produto, adicao, subtracao = operacoes(4,2)
print(produto)
print(adicao)
print(subtracao)


#como saber que é uma tupla? ela aparece com parênteses()
#lista usa colchetes []
#dicionario usa chaves {}
#type mostra o tipo da variável ou lista, etc
