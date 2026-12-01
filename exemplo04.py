# executar por 3 vezes # Programção mais separados # analise de dados 
for i in range(3):
    print('\nMédia de produção por funcionários')
    print(40*'-')

    try:
        total_produtos = float(input('Informe o total de produtos fabricados: '))
        vendedores = int(input('qtd de vendedores: '))
        media = total_produtos / vendedores
        print(f'Média de produção por funcionário: {media}')

    except Exception as e:
        print(f'erro inesperado!! {e}')
        