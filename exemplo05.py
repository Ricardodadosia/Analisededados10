print('\nMédia de produção por funcionários')
print(40*'-')

try:
    total_produtos = float(input('Informe o total de produtos fabricados: '))
    vendedores = int(input('qtd de vendedores: '))
    media = total_produtos / vendedores
    
except Exception as e:
    print(f'erro inesperado!! {e}')

else:
    print(40*'-')
    print(f'Média: {media}')       

finally:
    print(f'Operação finalizada com sucesso!!')

print('\nPrograma encerrado')



#-------------------------------------------------------------------------------------------------

