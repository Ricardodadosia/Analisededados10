#print('\nMédia de produção por funcionários')
#print(40*'-')

#try:
#    total_produtos = float(input('Informe o total de produtos fabricados: '))
    #vendedores = int(input('qtd de vendedores: '))
   #  print(f'Média de produção por funcionário: {media}')

#except ValueError:
 #   print('\nerro!! informe apenas números...')

#---------------------------------------------------------------------------------------------------------------
#print('\nMédia de produção por funcionários')
#print(40*'-')

##   total_produtos = float(input('Informe o total de produtos fabricados: '))
  #  vendedores = int(input('qtd de vendedores: '))
    
   # media = total_produtos / vendedores
    #print(f'Média de produção por funcionário: {media}')

#except ValueError:
 #   print('\nerro!! informe apenas números...')

#except ZeroDivisionError:
#     print('\nErros!! Qtd de vendedores não pode ser zero...')

#--------------------------------------------------------------------------------------------------     

print('\nMédia de produção por funcionários')
print(40*'-')

try:
    total_produtos = float(input('Informe o total de produtos fabricados: '))
    vendedores = int(input('qtd de vendedores: '))
    
    media = total_produtos / vendedores
    print(f'Média de produção por funcionário: {media}')

except (ValueError, ZeroDivisionError):
      print('Erro nao digite letras e nen zero para vendedores')

except keyboardInterrupt:
    print('Programa encerrado pelo usuário...')    
 



