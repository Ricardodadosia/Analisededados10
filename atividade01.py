print('\nPrograma caixa eletronico')
print(40 * '-')

saldo_inicial = 1000.0
saldo_final = saldo_inicial

try:
    saque = float(input('Informe o valor do saque: '))

    if saque <= 0:
        print('Erro!! Informe um valor maior que zero.')
    elif saque > saldo_inicial:
        print('Erro!! Saldo insuficiente para este saque.')
    else:
        saldo_final = saldo_inicial - saque

except ValueError:
    print('Erro!! Informe apenas números...')

else:
    print(f'Valor final: {saldo_final:.2f}')

finally:
    print('Operação encerrada.')

print('\nPrograma encerrado')