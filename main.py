perguntas = [
    {
        'Pergunta': 'Quanto é 2 + 2',
        'Opções': ['1', '2', '4', '5'],
        'Resposta': '4',
    },
    {
        'Pergunta': 'Quanto é 5 x 5?',
        'Opções': ['25', '55', '10', '51'],
        'Resposta': '25'
    },
    {
        'Pergunta': 'Quanto é 10 / 2?',
        'Opções': ['4', '5', '6', '7'],
        'Resposta': '5'
    }
]


# Percorrendo a lista de dicionário
for x in range(len(perguntas)):

    # Acessando cada elemento da lista (dicionário) e a chave 'Pergunta' de cada dicionário acessado.
    print(perguntas[x]['Pergunta'])
    
    '''
    Se o x (índice) atual for 0 [dicionário na posição 0 da lista]
    if x == 0:
        # acessamos o elemento '2' e '2' da string armazenada na chave 'Pergunta' do dicionario[0] da lista e convertemos para o tipo int.
        # resposta = int(perguntas[x]['Pergunta'][9]) + int(perguntas[x]['Pergunta'][13])

        # Para menor fragilidade, irei usar a resposta armazenada no dicionário
        resposta = int(perguntas[x]['Resposta'])
    elif x == 1:
        # acessamos o elemento '5' e '5' da string armazenada na chave 'Pergunta' do dicionario[1] da lista e convertemos para o tipo int.
        # resposta = int(perguntas[x]['Pergunta'][9]) * int(perguntas[x]['Pergunta'][13])
        resposta = int(perguntas[x]['Resposta'])
    elif x == 2:
            # acessamos o elemento '1', '0' e '5' da string armazenada na chave 'Pergunta' do dicionario[2] da lista e convertemos para o tipo int.
        # resposta = int(perguntas[x]['Pergunta'][9] + (perguntas[x]['Pergunta'][10])) // int(perguntas[x]['Pergunta'][14])
        resposta = int(perguntas[x]['Resposta'])
        
            # Fiz um debug para corrigir um bug durante a construlção do programa.

            # Tinha acessado somente o '1' e o '5', esquecendo de pegar o '0' para cocatenar com o '1'.
            # Ou seja, estava dividindo '1' por '5', ao invés de '10' por '5'.
        
        # print(int(perguntas[x]['Pergunta'][9]))
        # print(int(perguntas[x]['Pergunta'][14]))
    else:
        # Somente para ignorar
        pass
    '''

    resposta = int(perguntas[x]['Resposta'])

    print('Opções: ')

    # Percorrendo a lista armazenada na chave de opções de cada elemento da lista (dicionário)
    for i in range(len(perguntas[x]['Opções'])):
        # Armazenando todos os numeros contido na lista.
        opcoes = int(perguntas[x]['Opções'][i]) 
        # Exibindo as informações de forma intuitiva.
        print(f'{i}) {opcoes}')

    
    opcao = int(input('\nEscolha uma opção: '))
    # print(f'Opção escolhida: {opcaoEscolhida}')
    # print(f'Calculo: {resposta}')

    if opcao < len(perguntas[x]['Opções']) and opcao >= 0:

        '''
            Aqui, pegamos da variável 'opcao' um índice que corresponde aos índices da lista dos dicionários armazenadas nas chaves 'Opções'.
            Depois, convertemos o valor para um número inteiro.
        '''
        opcaoEscolhida = int(perguntas[x]['Opções'][opcao])


        if opcaoEscolhida == resposta:
            print('Acertou!')
        else:
            print('Errou!')
    else:
        print('Opção inválida.')

        