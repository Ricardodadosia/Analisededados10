saldo = 1000.00

print("===== CAIXA ELETRÔNICO =====")
print(f"Saldo disponível: R$ {saldo:.2f}")

try:
    saque = float(input("Digite o valor que deseja sacar: R$ ").replace(",", "."))

    if saque < 10:
        print("ERRO: O saque mínimo é de R$ 10,00.")

    elif saque > saldo:
        print("ERRO: Saldo insuficiente.")

    else:
        saldo = saldo - saque

        print("Saque realizado com sucesso!")
        print(f"Valor sacado: R$ {saque:.2f}")
        print(f"Saldo restante: R$ {saldo:.2f}")

except ValueError:
    print("ERRO: Digite um valor numérico válido.")

finally:
    print("Operação encerrada.")